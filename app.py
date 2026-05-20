from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import mysql.connector

app = Flask(__name__, static_folder='static')
CORS(app)

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword",
    database="student_management"
)

cursor = db.cursor(dictionary=True)

# Serve Frontend
@app.route('/')
def home():
    return send_from_directory('static', 'index.html')


# ===============================
# GET ALL STUDENTS
# ===============================
@app.route('/api/students', methods=['GET'])
def get_students():
    cursor.execute("SELECT * FROM students ORDER BY id DESC")
    students = cursor.fetchall()
    return jsonify(students)


# ===============================
# ADD STUDENT
# ===============================
@app.route('/api/students', methods=['POST'])
def add_student():
    data = request.json

    full_name = data.get('full_name')
    email = data.get('email')
    phone = data.get('phone')
    course = data.get('course')

    if not full_name or not email or not phone or not course:
        return jsonify({"error": "All fields are required"}), 400

    query = """
        INSERT INTO students (full_name, email, phone, course)
        VALUES (%s, %s, %s, %s)
    """

    values = (full_name, email, phone, course)

    try:
        cursor.execute(query, values)
        db.commit()

        return jsonify({
            "message": "Student added successfully"
        }), 201

    except mysql.connector.Error as err:
        return jsonify({"error": str(err)}), 400


# ===============================
# UPDATE STUDENT
# ===============================
@app.route('/api/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json

    query = """
        UPDATE students
        SET full_name=%s, email=%s, phone=%s, course=%s
        WHERE id=%s
    """

    values = (
        data['full_name'],
        data['email'],
        data['phone'],
        data['course'],
        id
    )

    cursor.execute(query, values)
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student updated successfully"})


# ===============================
# DELETE STUDENT
# ===============================
@app.route('/api/students/<int:id>', methods=['DELETE'])
def delete_student(id):

    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"})


# ===============================
# SEARCH STUDENT
# ===============================
@app.route('/api/students/search', methods=['GET'])
def search_students():

    q = request.args.get('q', '')

    query = """
        SELECT * FROM students
        WHERE full_name LIKE %s
        OR course LIKE %s
    """

    search = f"%{q}%"

    cursor.execute(query, (search, search))
    students = cursor.fetchall()

    return jsonify(students)


# ===============================
# RUN SERVER
# ===============================
if __name__ == '__main__':
    app.run(debug=True)