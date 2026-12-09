
const API_URL = "https://beep-job-feed-muun.onrender.com/jobs";

const jobList = document.getElementById("jobList");
const resultCount = document.getElementById("resultCount");

const searchInput = document.getElementById("searchInput");
const cityFilter = document.getElementById("cityFilter");
const searchButton = document.getElementById("searchButton");


// Fetch jobs from the backend
async function fetchJobs() {
    const keyword = searchInput.value.trim();
    const city = cityFilter.value;

    const params = new URLSearchParams();

    if (city) {
        params.append("city", city);
    }

    if (keyword) {
        params.append("q", keyword);
    }

    params.append("fresher_only", "true");

    jobList.innerHTML = '<p class="empty-message">Loading jobs...</p>';
    resultCount.textContent = "Loading...";

    try {
        const response = await fetch(`${API_URL}?${params.toString()}`);

        if (!response.ok) {
            throw new Error("Failed to fetch jobs");
        }

        const jobs = await response.json();

        displayJobs(jobs);

    } catch (error) {
        console.error("Error:", error);

        jobList.innerHTML = `
            <p class="empty-message">
                Unable to load jobs. Please check whether the backend server is running.
            </p>
        `;

        resultCount.textContent = "Error loading jobs";
    }
}


// Display job cards
function displayJobs(jobs) {
    jobList.innerHTML = "";

    resultCount.textContent =
        `${jobs.length} opportunities found`;

    if (jobs.length === 0) {
        jobList.innerHTML = `
            <p class="empty-message">
                No jobs found. Try another search or city.
            </p>
        `;
        return;
    }

    jobs.forEach(job => {
        const card = document.createElement("article");
        card.className = "job-card";

        const title = document.createElement("h3");
        title.textContent = job.title;

        const company = document.createElement("p");
        company.className = "company";
        company.textContent = job.company;

        const details = document.createElement("div");
        details.className = "job-details";

        [job.city, job.experience, `Posted: ${job.posted_on}`]
            .forEach(detail => {
                const span = document.createElement("span");
                span.textContent = detail;
                details.appendChild(span);
            });

        const applyLink = document.createElement("a");
        applyLink.className = "apply-link";
        applyLink.textContent = "View opportunity →";
        applyLink.href = job.url;
        applyLink.target = "_blank";
        applyLink.rel = "noopener noreferrer";

        card.append(title, company, details, applyLink);
        jobList.appendChild(card);
    });
}


// Search when button is clicked
searchButton.addEventListener("click", fetchJobs);


// Load jobs when the page opens
fetchJobs();
