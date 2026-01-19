function selectPlan(planName, monthlyRate, billingMonths) {
    const totalAmount = monthlyRate * billingMonths;

    // Store data so the next page (pay.html) knows what to charge
    localStorage.setItem('pendingPlanName', planName);
    localStorage.setItem('pendingPlanTotal', totalAmount);

    console.log(`Plan: ${planName} | Total to pay: ₹${totalAmount}`);
    
    // Move to the premium checkout page
    window.location.href = "pay.html";
}