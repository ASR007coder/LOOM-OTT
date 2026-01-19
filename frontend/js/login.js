async function login() {
    const phone = document.getElementById('phone').value;
    const password = document.getElementById('pass').value;

    const res = await fetch('http://localhost:8000/auth/login', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ phone, password })
    });

    const data = await res.json();
    if (res.ok) {
        localStorage.setItem('token', data.access_token);
        window.location.href = "home/home.html";
    } else {
        alert("Invalid Credentials");
    }
}
function togglePassword(inputId, iconElement) {
    const passwordInput = document.getElementById(inputId);
    
    if (passwordInput.type === "password") {
        passwordInput.type = "text";
        iconElement.innerText = "🔒"; // Change icon to locked or 'eye-off'
    } else {
        passwordInput.type = "password";
        iconElement.innerText = "👁️"; // Change back to eye
    }
}