// Function to fetch and display the timetable
async function load() {
    try {
        const res = await fetch('/get');
        const data = await res.json();
        const body = document.querySelector('tbody');
        
        body.innerHTML = data.map(d => `
            <tr>
                <td><strong>${d.day_of_week}</strong></td>
                <td>${d.class_name}</td>
                <td>${d.subject}</td>
                <td>${d.teacher}</td>
                <td>${d.start_time} - ${d.end_time}</td>
                <td>
                    <button class="delete-btn" onclick="deleteEntry(${d.id})">Delete</button>
                </td>
            </tr>
        `).join('');
    } catch (err) {
        console.error("Error loading data:", err);
    }
}

// Function to save a new class
async function save() {
    const data = {
        class_name: document.getElementById('class_name').value,
        subject: document.getElementById('subject').value,
        teacher: document.getElementById('teacher').value,
        start_time: document.getElementById('start_time').value,
        end_time: document.getElementById('end_time').value,
        day_of_week: document.getElementById('day').value
    };

    if (!data.class_name || !data.subject) {
        alert("Please fill in the Class and Subject!");
        return;
    }

    await fetch('/add', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    
    // Clear inputs after saving
    document.querySelectorAll('input').forEach(input => input.value = '');
    load();
}

// Function to delete an entry
async function deleteEntry(id) {
    if (confirm("Remove this class from the timetable?")) {
        await fetch(`/delete/${id}`, { method: 'DELETE' });
        load();
    }
}

// Initialize the table when the page opens
load();
function filterTable() {
    // 1. Get the text from the search bar
    const input = document.getElementById("searchInput");
    const filter = input.value.toUpperCase();
    const table = document.getElementById("list");
    const tr = table.getElementsByTagName("tr");

    // 2. Loop through all table rows (except the header)
    for (let i = 1; i < tr.length; i++) {
        const tdSubject = tr[i].getElementsByTagName("td")[2]; // Subject column
        const tdTeacher = tr[i].getElementsByTagName("td")[3]; // Teacher column
        
        if (tdSubject || tdTeacher) {
            const txtValueSubject = tdSubject.textContent || tdSubject.innerText;
            const txtValueTeacher = tdTeacher.textContent || tdTeacher.innerText;
            
            // 3. If the search text matches Subject OR Teacher, show the row
            if (txtValueSubject.toUpperCase().indexOf(filter) > -1 || 
                txtValueTeacher.toUpperCase().indexOf(filter) > -1) {
                tr[i].style.display = "";
            } else {
                tr[i].style.display = "none";
            }
        }
    }
}