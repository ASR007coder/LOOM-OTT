async function loadStats() {
    try {
        const response = await fetch('http://127.0.0.1:8000/auth/admin/stats');
        const data = await response.json();

        document.getElementById('stat-total').innerText = data.total;
        document.getElementById('stat-paid').innerText = data.paid;
        document.getElementById('stat-unpaid').innerText = data.unpaid;
        document.getElementById('stat-login').innerText = data.active_logins;
    } catch (error) {
        console.error("Error loading admin stats:", error);
    }
}
async function loadActiveUsers() {
    try {
        // 1. Fetch data from your FastAPI endpoint
        const response = await fetch('http://127.0.0.1:8000/auth/admin/active-users-list');
        const users = await response.json();

        // 2. Select the table body
        const listContainer = document.getElementById('active-users-list');
        
        // 3. Clear existing rows so we don't duplicate on refresh
        listContainer.innerHTML = "";

        // 4. Loop through the users and create table rows
        users.forEach(user => {
            const row = `
                <tr>
                    <td><strong>${user.name}</strong></td>
                    <td>${user.phone}</td>
                    <td>${user.state}, ${user.country}</td>
                    <td>
                        <span class="badge ${user.status.toLowerCase()}">
                            ${user.status}
                        </span>
                    </td>
                </tr>
            `;
            listContainer.innerHTML += row;
        });

    } catch (error) {
        console.error("Error loading active user list:", error);
    }
}

// Update the initialization logic to run BOTH functions
function refreshDashboard() {
    loadStats();        // Updates the 4 count cards
    loadActiveUsers();  // Updates the detailed user table
}

// Refresh every 30 seconds (don't over-refresh the cloud logs to save costs)
setInterval(refreshDashboard, 30000);
window.onload = refreshDashboard;
// Refresh stats every 10 seconds
setInterval(loadStats, 10000);
window.onload = loadStats;