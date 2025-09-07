document.addEventListener("DOMContentLoaded", function () {
    const sidebar = document.querySelector(".sidebar");
    const toggleBtn = document.createElement("div");

    toggleBtn.classList.add("sidebar-toggle");
    toggleBtn.innerHTML = "&#9776;"; // Hamburger menu icon
    document.body.appendChild(toggleBtn);

    toggleBtn.addEventListener("click", function () {
        sidebar.classList.toggle("active");
    });
});
