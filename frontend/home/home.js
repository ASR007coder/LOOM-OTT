// --- LOAD MOVIES ---
async function loadMovies() {
    const container = document.getElementById('catalog-container');
    try {
        const response = await fetch('http://127.0.0.1:8000/auth/movies');
        const movies = await response.json();
        
        container.innerHTML = ""; // Clear loader
        const genres = [...new Set(movies.map(m => m.genre))];

        genres.forEach(genre => {
            const section = document.createElement('div');
            section.className = "genre-section";
            section.innerHTML = `<h2 class="genre-title">${genre}</h2><div class="movie-row"></div>`;
            const row = section.querySelector('.movie-row');
            
            movies.filter(m => m.genre === genre).forEach(movie => {
                const card = document.createElement('div');
                card.className = 'movie-card';
                card.innerHTML = `
                    <img src="thumbnails/${movie.thumbnail}">
                    <p class="movie-title-text">${movie.title}</p>
                `;
                card.onclick = () => guard('watch', movie);
                row.appendChild(card);
            });
            container.appendChild(section);
        });
    } catch (e) {
        console.error("Fetch Error:", e);
    }
}

// --- PLAN & SIDEBAR LOGIC ---
function toggleSidebar() {
    document.getElementById('sidebar').classList.toggle('active');
}

function togglePlanDetails() {
    document.getElementById('plan-details-slide').classList.toggle('open');
    document.getElementById('plan-chevron').classList.toggle('rotate-chevron');
}

async function updateSidebarPlan() {
    const token = localStorage.getItem('token');
    if (!token) return;

    try {
        const response = await fetch(`http://127.0.0.1:8000/auth/status?token=${token}`);
        const data = await response.json();
        
        if (data.is_active) {
            document.getElementById('display-plan-name').innerText = (data.plan || "Premium") + " Plan";
            document.getElementById('display-plan-expiry').innerText = "Expires: " + data.expires_on.split('T')[0];
        } else {
            document.getElementById('display-plan-name').innerText = "Free User";
        }
    } catch (e) {
        console.error("Plan status error:", e);
    }
}

function logout() {
    localStorage.removeItem('token');
    window.location.href = "../login.html";
}

// --- INIT ---
window.onload = () => {
    loadMovies();
    updateSidebarPlan();
};