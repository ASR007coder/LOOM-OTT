async function register() {
    // 1. Capture all values
    const firstName = document.getElementById('fname').value.trim();
    const middleName = document.getElementById('mname').value.trim() || null;
    const lastName = document.getElementById('lname').value.trim();
    const phone = document.getElementById('phone').value;
    const country = document.getElementById('country').value;
    const state = document.getElementById('state').value;
    const ageValue = document.getElementById('age').value;
    const password = document.getElementById('pass').value;
    const confirmPassword = document.getElementById('cpass').value;

    // 2. Build the exact JSON object the Backend Schema expects
    const payload = {
        first_name: firstName,
        middle_name: middleName || null, // Convert empty string to null
        last_name: lastName,
        phone: phone,
        country: country,
        state: state,
        age: parseInt(ageValue), // MUST be an integer
        password: password,
        confirm_password: confirmPassword
    };

    try {
        const response = await fetch('http://localhost:8000/auth/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const result = await response.json();

        if (response.ok) {
            alert("Registration Successful! Please Sign In.");
            window.location.href = "login.html";
        } else {
            // This will tell you exactly which field failed validation
            console.log("Validation Error Details:", result.detail);
            alert("Error: " + JSON.stringify(result.detail));
        }
    } catch (error) {
        console.error("Connection Error:", error);
        alert("Could not connect to the server.");
    }
}