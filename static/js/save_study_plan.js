document.getElementById("savePlanButton").addEventListener("click", function() {
    let planName = document.getElementById("planName").value;
    
    let subjects = [];
    let chapters = [];
    let assignments = [];

    document.querySelectorAll(".calendar-item").forEach(item => {
        let itemName = item.innerText;
        let date = item.closest(".calendar-cell").getAttribute("data-date"); // Get date from calendar

        if (item.classList.contains("subject-label")) {
            subjects.push({ name: itemName, date: date });
        } else if (item.classList.contains("chapter-label")) {
            chapters.push({ name: itemName, date: date });
        } else if (item.classList.contains("assignment-label")) {
            let deadline = item.getAttribute("data-deadline");
            assignments.push({ name: itemName, deadline: deadline, date: date });
        }
    });

    let studyPlanData = {
        plan_name: planName,
        subjects: subjects,
        chapters: chapters,
        assignments: assignments
    };

    fetch("/save-study-plan/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCSRFToken()
        },
        body: JSON.stringify(studyPlanData)
    })
    .then(response => response.json())
    .then(data => alert(data.message))
    .catch(error => console.error("Error:", error));
});

function getCSRFToken() {
    return document.cookie.split('; ')
        .find(row => row.startsWith('csrftoken='))
        ?.split('=')[1];
}
