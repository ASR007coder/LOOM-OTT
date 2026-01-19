window.onload = () => {
    // 1. Get info from selection page
    const planName = localStorage.getItem("pendingPlanName") || "Monthly";
    const planTotal = localStorage.getItem("pendingPlanTotal") || "199";

    document.getElementById("plan-display").innerText = planName + " Plan";
    document.getElementById("price-display").innerText = "₹" + planTotal;
};

// TAB SWITCH
function switchTab(e, tab) {
    // Remove active class from all buttons
    document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
    // Add active class to clicked button
    e.currentTarget.classList.add("active");

    // Hide all sections
    document.querySelectorAll(".method-content").forEach(s => s.classList.add("hidden"));

    // Show selected section
    const targetId = tab + "-section";
    const targetSection = document.getElementById(targetId);
    if (targetSection) {
        targetSection.classList.remove("hidden");
    }
}

// THE REAL PAYMENT LOGIC
async function processPayment() {
    const token = localStorage.getItem('token');
    const planName = localStorage.getItem('pendingPlanName') || "Monthly";

    if (!token) {
        alert("Session expired. Please login again.");
        window.location.href = "../login.html";
        return;
    }

    try {
        console.log("Starting payment for:", planName);

        // 1. CALL BACKEND: Create the Order
        // We pass plan_name so the backend knows the duration (Monthly/Yearly etc)
        const createRes = await fetch(`http://127.0.0.1:8000/auth/payment/create?token=${token}&plan_name=${planName}`, { 
            method: 'POST' 
        });
        
        if (!createRes.ok) {
            const errorData = await createRes.json();
            throw new Error(errorData.detail || "Failed to create order");
        }
        
        const orderData = await createRes.json();
        const orderId = orderData.order_id;
        console.log("Order Created:", orderId);

        // 2. CALL BACKEND: Confirm the Order
        const confirmRes = await fetch(`http://127.0.0.1:8000/auth/payment/confirm?token=${token}&order_id=${orderId}`, { 
            method: 'POST' 
        });

        if (confirmRes.ok) {
            console.log("Payment Confirmed in DB");
            redirectToResult("success");
        } else {
            console.error("Payment Confirmation Failed");
            redirectToResult("failure");
        }

    } catch (error) {
        console.error("Backend Connection Error:", error.message);
        redirectToResult("failure");
    }
}

function redirectToResult(status) {
    window.location.href = `result.html?status=${status}`;
}