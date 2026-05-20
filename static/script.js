const API = "http://localhost:5000/api/students";

const form = document.getElementById("studentForm");
const table = document.getElementById("studentTable");
const totalStudents = document.getElementById("totalStudents");
const searchInput = document.getElementById("searchInput");

let editId = null;


// =========================
// LOAD STUDENTS
// =========================
async function loadStudents() {

    const res = await fetch(API);
    const students = await res.json();

    displayStudents(students);
}


// =========================
// DISPLAY STUDENTS
// =========================
function displayStudents(students) {

    table.innerHTML = "";

    totalStudents.textContent = students.length;

    students.forEach(student => {

        table.innerHTML += `
            <tr>
                <td>${student.full_name}</td>
                <td>${student.email}</td>
                <td>${student.phone}</td>
                <td>${student.course}</td>
                <td>${student.enrolled_on}</td>

                <td>
                    <button class="edit-btn"
                        onclick="editStudent(${student.id},
                        '${student.full_name}',
                        '${student.email}',
                        '${student.phone}',
                        '${student.course}')">
                        Edit
                    </button>

                    <button class="delete-btn"
                        onclick="deleteStudent(${student.id})">
                        Delete
                    </button>
                </td>
            </tr>
        `;
    });
}


// =========================
// ADD / UPDATE STUDENT
// =========================
form.addEventListener("submit", async (e) => {

    e.preventDefault();

    const student = {
        full_name: document.getElementById("full_name").value,
        email: document.getElementById("email").value,
        phone: document.getElementById("phone").value,
        course: document.getElementById("course").value
    };

    if (editId === null) {

        await fetch(API, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(student)
        });

    } else {

        await fetch(`${API}/${editId}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(student)
        });

        editId = null;
    }

    form.reset();
    loadStudents();
});


// =========================
// EDIT STUDENT
// =========================
function editStudent(id, name, email, phone, course) {

    document.getElementById("full_name").value = name;
    document.getElementById("email").value = email;
    document.getElementById("phone").value = phone;
    document.getElementById("course").value = course;

    editId = id;
}


// =========================
// DELETE STUDENT
// =========================
async function deleteStudent(id) {

    const confirmDelete = confirm("Are you sure?");

    if (confirmDelete) {

        await fetch(`${API}/${id}`, {
            method: "DELETE"
        });

        loadStudents();
    }
}


// =========================
// SEARCH STUDENT
// =========================
searchInput.addEventListener("keyup", async () => {

    const q = searchInput.value;

    const res = await fetch(
        `http://localhost:5000/api/students/search?q=${q}`
    );

    const students = await res.json();

    displayStudents(students);
});


// =========================
// INITIAL LOAD
// =========================
loadStudents();