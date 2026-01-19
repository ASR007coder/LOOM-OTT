async function guard(actionType, movie = null) {
    const token = localStorage.getItem('token');

    // 1. Basic Security: No token, no entry
    if (!token) {
        window.location.href = "../login.html";
        return;
    }

    // 2. Sidebar Toggle
    if (actionType === 'menu') {
        if (typeof toggleSidebar === "function") {
            toggleSidebar();
        } else {
            window.toggleSidebar();
        }
    } 
    
    // 3. Watch Logic
    else if (actionType === 'watch') {
        // If movie is FREE, open it immediately
        if (movie.is_premium === false) {
            console.log("Free movie. Enjoy!");
            window.open(`https://www.youtube.com/watch?v=${movie.youtube_id}`, '_blank');
            return;
        }

        // If movie is PREMIUM, ask the Backend for the TRUTH
        try {
            console.log("Checking subscription status with backend...");
            const response = await fetch(`http://127.0.0.1:8000/auth/status?token=${token}`);
            const data = await response.json();

            if (data.is_active === true) {
    window.open(`https://www.youtube.com/watch?v=${movie.youtube_id}`, '_blank');
} else {
    // REMOVED ALERT -> Direct Redirect
    window.location.href = "../Payment/payment.html";
}
        } catch (error) {
            console.error("Security Check Failed:", error);
            alert("Connection error. Please try again.");
        }
    }
}