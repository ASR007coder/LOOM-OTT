const params = new URLSearchParams(window.location.search);
const status = params.get("status");

const content = document.getElementById("content");
const fill = document.getElementById("fill");

if (status === "success") {
    content.innerHTML = `
        <div class="icon success"><i class="fa-solid fa-check"></i></div>
        <h2>Payment Successful</h2>
    `;
    fill.style.background = "#4bb543";
} else {
    content.innerHTML = `
        <div class="icon failure"><i class="fa-solid fa-xmark"></i></div>
        <h2>Payment Failed</h2>
    `;
    fill.style.background = "#e50914";
}

setTimeout(() => fill.style.width = "100%", 50);

setTimeout(() => {
    window.location.href = "../Home/home.html";
}, 3000);
