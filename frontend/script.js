

const API_URL = "http://127.0.0.1:8000";

let uploadedFilename = null;

// Chart instances
let skillsChartInstance = null;
let jobsChartInstance = null;
let skillGapChartInstance = null;


// ======================================
// HTML ELEMENT REFERENCES
// ======================================

const uploadForm = document.getElementById("uploadForm");
const resumeFile = document.getElementById("resumeFile");
const uploadMessage = document.getElementById("uploadMessage");
const resumeName = document.getElementById("resumeName");
const analyzeButton = document.getElementById("analyzeButton");
const uploadButton = document.getElementById("uploadButton");


// ======================================
// MESSAGE FUNCTION
// ======================================

function showMessage(message, isError = false) {
    uploadMessage.textContent = message;
    uploadMessage.style.color = isError ? "red" : "green";
}


// ======================================
// FETCH API
// ======================================

async function fetchAPI(url) {
    const response = await fetch(url);

    let data;

    try {
        data = await response.json();
    } catch {
        throw new Error("Invalid response from the backend.");
    }

    if (!response.ok) {
        throw new Error(data.detail || "API request failed.");
    }

    return data;
}


// ======================================
// DESTROY EXISTING CHARTS
// ======================================

function destroyCharts() {
    if (skillsChartInstance) {
        skillsChartInstance.destroy();
        skillsChartInstance = null;
    }

    if (jobsChartInstance) {
        jobsChartInstance.destroy();
        jobsChartInstance = null;
    }

    if (skillGapChartInstance) {
        skillGapChartInstance.destroy();
        skillGapChartInstance = null;
    }
}


// ======================================
// CLEAR RESULTS
// ======================================

function clearResults() {
    document.getElementById("candidateProfile").textContent =
        "Candidate profile will appear after analysis.";

    document.getElementById("skillsResult").textContent =
        "No skills available.";

    document.getElementById("matchingResult").textContent =
        "No matching results.";

    document.getElementById("skillGapResult").textContent =
        "No skill gap results.";

    document.getElementById("jobRecommendations").textContent =
        "No recommendations available.";

    destroyCharts();
}


// ======================================
// DISPLAY CANDIDATE PROFILE
// ======================================

function displayCandidateProfile(profile) {
    const container = document.getElementById("candidateProfile");
    container.innerHTML = "";

    if (!profile) {
        container.textContent = "Candidate profile not available.";
        return;
    }

    // EDUCATION

    const educationHeading = document.createElement("h3");
    educationHeading.textContent = "Education";
    container.appendChild(educationHeading);

    const education = profile.education || {};

    if (education.Degree && education.Degree.length > 0) {
        education.Degree.forEach((degree, index) => {
            const degreeElement = document.createElement("p");
            degreeElement.textContent = "Degree: " + degree;
            container.appendChild(degreeElement);

            if (education.CGPA && education.CGPA[index]) {
                const cgpaElement = document.createElement("p");
                cgpaElement.textContent =
                    "CGPA: " + education.CGPA[index];

                container.appendChild(cgpaElement);
            }

            if (
                education["Graduation Period"] &&
                education["Graduation Period"][index]
            ) {
                const period = education["Graduation Period"][index];

                const periodElement = document.createElement("p");
                periodElement.textContent =
                    "Graduation Period: " + period.join(" - ");

                container.appendChild(periodElement);
            }
        });
    } else {
        const noEducation = document.createElement("p");
        noEducation.textContent = "Education details not available.";
        container.appendChild(noEducation);
    }


    // EXPERIENCE

    const experienceHeading = document.createElement("h3");
    experienceHeading.textContent = "Experience";
    container.appendChild(experienceHeading);

    const experiences = profile.experience || [];

    if (experiences.length > 0) {
        experiences.forEach(item => {
            const card = document.createElement("div");
            card.className = "experience-card";

            const organization = document.createElement("h4");
            organization.textContent =
                item.organization || "Organization";

            const role = document.createElement("p");
            role.textContent =
                "Role: " + (item.role || "Not available");

            const duration = document.createElement("p");
            duration.textContent =
                "Duration: " + (item.duration || "Not available");

            card.append(organization, role, duration);

            (item.description || []).forEach(description => {
                const descriptionElement = document.createElement("p");
                descriptionElement.textContent = "• " + description;
                card.appendChild(descriptionElement);
            });

            container.appendChild(card);
        });
    } else {
        const noExperience = document.createElement("p");
        noExperience.textContent = "No experience details found.";
        container.appendChild(noExperience);
    }


    // PROJECTS

    const projectsHeading = document.createElement("h3");
    projectsHeading.textContent = "Projects";
    container.appendChild(projectsHeading);

    const projects = profile.projects || [];

    if (projects.length > 0) {
        const projectList = document.createElement("ul");

        projects.forEach(project => {
            const listItem = document.createElement("li");
            listItem.textContent = project;
            projectList.appendChild(listItem);
        });

        container.appendChild(projectList);
    } else {
        const noProjects = document.createElement("p");
        noProjects.textContent = "No projects found.";
        container.appendChild(noProjects);
    }
}


// ======================================
// DISPLAY SKILLS
// ======================================

function displaySkills(skills) {
    const container = document.getElementById("skillsResult");
    container.innerHTML = "";

    if (!Array.isArray(skills) || skills.length === 0) {
        container.textContent = "No skills found.";
        return;
    }

    skills.forEach(skill => {
        const tag = document.createElement("span");
        tag.className = "skill-tag";
        tag.textContent = skill;
        container.appendChild(tag);
    });

    // Update skills chart
    createSkillsChart(skills);
}


// ======================================
// SKILLS DISTRIBUTION CHART
// ======================================

function createSkillsChart(skills) {
    if (typeof Chart === "undefined") {
        console.error("Chart.js is not loaded.");
        return;
    }

    const canvas = document.getElementById("skillsChart");

    if (!canvas) return;

    if (skillsChartInstance) {
        skillsChartInstance.destroy();
    }

    // Categorize extracted skills
    const categories = {
        "Programming": [
            "Python", "Java", "C", "C++", "JavaScript"
        ],
        "AI / ML": [
            "Machine Learning", "Deep Learning",
            "Generative AI", "LangChain", "LangGraph",
            "LLMs", "RAG", "AI Agents"
        ],
        "Web Development": [
            "HTML", "CSS", "React.js", "Node.js",
            "Express.js", "FastAPI"
        ],
        "Database": [
            "MongoDB", "MySQL", "SQL", "PostgreSQL"
        ],
        "Tools": [
            "Docker", "Git", "GitHub", "Streamlit"
        ]
    };

    const counts = {
        "Programming": 0,
        "AI / ML": 0,
        "Web Development": 0,
        "Database": 0,
        "Tools": 0,
        "Other": 0
    };

    skills.forEach(skill => {
        let found = false;

        for (const category in categories) {
            const matched = categories[category].some(
                item => item.toLowerCase() === skill.toLowerCase()
            );

            if (matched) {
                counts[category]++;
                found = true;
                break;
            }
        }

        if (!found) {
            counts["Other"]++;
        }
    });

    skillsChartInstance = new Chart(canvas, {
        type: "doughnut",

        data: {
            labels: Object.keys(counts),

            datasets: [{
                label: "Number of Skills",
                data: Object.values(counts)
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    position: "bottom"
                },

                title: {
                    display: true,
                    text: "Resume Skills by Category"
                }
            }
        }
    });
}


// ======================================
// DISPLAY JOB MATCHING WITH PROGRESS BARS
// ======================================

function displayMatching(result) {
    const container = document.getElementById("matchingResult");
    container.innerHTML = "";

    if (!result) {
        container.textContent = "No matching results.";
        return;
    }

    const scores = [
        {
            label: "Required Skills Match",
            value: Number(result.required_match) || 0
        },
        {
            label: "Preferred Skills Match",
            value: Number(result.preferred_match) || 0
        },
        {
            label: "Overall Match Score",
            value: Number(result.final_score) || 0
        }
    ];

    scores.forEach(item => {
        const safeValue = Math.min(100, Math.max(0, item.value));

        const section = document.createElement("div");
        section.className = "score-section";

        const heading = document.createElement("div");
        heading.className = "score-heading";

        const label = document.createElement("span");
        label.textContent = item.label;

        const percentage = document.createElement("strong");
        percentage.textContent = safeValue.toFixed(2) + "%";

        heading.append(label, percentage);

        const progressBackground = document.createElement("div");
        progressBackground.className = "progress-background";

        const progressFill = document.createElement("div");
        progressFill.className = "progress-fill";
        progressFill.style.width = safeValue + "%";

        progressBackground.appendChild(progressFill);

        section.append(heading, progressBackground);
        container.appendChild(section);
    });

    const matched = document.createElement("p");
    matched.className = "matched-skills";

    matched.textContent =
        "Matched Required Skills: " +
        ((result.matched_required_skills || []).join(", ") || "None");

    container.appendChild(matched);
}


// ======================================
// DISPLAY SKILL GAP
// ======================================

function displaySkillGap(result) {
    const container = document.getElementById("skillGapResult");
    container.innerHTML = "";

    if (!result) {
        container.textContent = "No skill gap results.";
        return;
    }

    const missingRequired =
        result.missing_required_skills || [];

    const missingPreferred =
        result.missing_preferred_skills || [];

    const required = document.createElement("p");
    required.textContent =
        "Missing Required Skills: " +
        (missingRequired.join(", ") || "None");

    const preferred = document.createElement("p");
    preferred.textContent =
        "Missing Preferred Skills: " +
        (missingPreferred.join(", ") || "None");

    container.append(required, preferred);
}


// ======================================
// SKILL GAP CHART
// ======================================

function createSkillGapChart(matchingResult, gapResult) {
    if (typeof Chart === "undefined") {
        console.error("Chart.js is not loaded.");
        return;
    }

    const canvas = document.getElementById("skillGapChart");

    if (!canvas) return;

    if (skillGapChartInstance) {
        skillGapChartInstance.destroy();
    }

    const matchedSkills =
        matchingResult?.matched_required_skills || [];

    const missingSkills =
        gapResult?.missing_required_skills || [];

    skillGapChartInstance = new Chart(canvas, {
        type: "pie",

        data: {
            labels: ["Matched Required Skills", "Missing Required Skills"],

            datasets: [{
                data: [
                    matchedSkills.length,
                    missingSkills.length
                ]
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    position: "bottom"
                },

                title: {
                    display: true,
                    text: "Required Skills Comparison"
                }
            }
        }
    });
}


// ======================================
// DISPLAY JOB RECOMMENDATIONS
// ======================================

function displayRecommendations(jobs) {
    const container = document.getElementById("jobRecommendations");
    container.innerHTML = "";

    if (!Array.isArray(jobs) || jobs.length === 0) {
        container.textContent = "No job recommendations found.";
        return;
    }

    jobs.forEach((job, index) => {
        const card = document.createElement("div");
        card.className = "job-card";

        const title = document.createElement("h4");
        title.textContent =
            `${index + 1}. ${job.job_title || "Job Title"}`;

        const company = document.createElement("p");
        company.textContent =
            "Company: " + (job.company || "Not available");

        const score = document.createElement("p");
        score.textContent =
            "Match Score: " + (Number(job.final_score) || 0) + "%";

        const missing = document.createElement("p");
        missing.textContent =
            "Missing Skills: " +
            ((job.missing_required_skills || []).join(", ") || "None");

        card.append(title, company, score, missing);
        container.appendChild(card);
    });

    // Update job recommendation chart
    createJobsChart(jobs);
}


// ======================================
// JOB RECOMMENDATION CHART
// ======================================

function createJobsChart(jobs) {
    if (typeof Chart === "undefined") {
        console.error("Chart.js is not loaded.");
        return;
    }

    const canvas = document.getElementById("jobsChart");

    if (!canvas) return;

    if (jobsChartInstance) {
        jobsChartInstance.destroy();
    }

    const jobTitles = jobs.map(job => job.job_title || "Unknown Job");

    const scores = jobs.map(job =>
        Math.min(100, Math.max(0, Number(job.final_score) || 0))
    );

    jobsChartInstance = new Chart(canvas, {
        type: "bar",

        data: {
            labels: jobTitles,

            datasets: [{
                label: "Job Match Score (%)",
                data: scores,
                borderRadius: 8
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            indexAxis: "y",

            scales: {
                x: {
                    beginAtZero: true,
                    max: 100,
                    title: {
                        display: true,
                        text: "Match Score (%)"
                    }
                }
            },

            plugins: {
                legend: {
                    display: false
                },

                title: {
                    display: true,
                    text: "Recommended Jobs Match Scores"
                }
            }
        }
    });
}


// ======================================
// UPLOAD RESUME
// ======================================

uploadForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const file = resumeFile.files[0];

    if (!file) {
        showMessage("Please select a resume first.", true);
        return;
    }

    const extension = file.name.split(".").pop().toLowerCase();

    if (!["pdf", "docx"].includes(extension)) {
        showMessage("Only PDF and DOCX files are allowed.", true);
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadButton.disabled = true;
    analyzeButton.disabled = true;

    showMessage("Uploading resume...");

    try {
        const response = await fetch(`${API_URL}/upload-resume`, {
            method: "POST",
            body: formData
        });

        let data;

        try {
            data = await response.json();
        } catch {
            throw new Error("Invalid response from the backend.");
        }

        if (!response.ok) {
            throw new Error(data.detail || "Resume upload failed.");
        }

        if (!data.filename) {
            throw new Error("Backend did not return a filename.");
        }

        uploadedFilename = data.filename;

        sessionStorage.setItem("uploadedFilename", uploadedFilename);

        resumeName.textContent =
            "Uploaded Resume: " + uploadedFilename;

        analyzeButton.disabled = false;

        clearResults();

        showMessage("Resume uploaded successfully!");

    } catch (error) {
        showMessage(error.message, true);

    } finally {
        uploadButton.disabled = false;
    }
});


// ======================================
// RESTORE UPLOADED RESUME
// ======================================

window.addEventListener("DOMContentLoaded", function() {
    const savedFilename = sessionStorage.getItem("uploadedFilename");

    if (savedFilename) {
        uploadedFilename = savedFilename;

        resumeName.textContent =
            "Uploaded Resume: " + uploadedFilename;

        analyzeButton.disabled = false;
    }
});


// ======================================
// ANALYZE RESUME
// ======================================

analyzeButton.addEventListener("click", async function() {
    if (!uploadedFilename) {
        showMessage("Please upload a resume first.", true);
        return;
    }

    analyzeButton.disabled = true;
    analyzeButton.textContent = "Analyzing...";

    try {
        const filename = encodeURIComponent(uploadedFilename);

        // Clear old charts before generating new results
        destroyCharts();


        // 1. CANDIDATE PROFILE

        showMessage("Step 1: Generating candidate profile...");

        const profileData = await fetchAPI(
            `${API_URL}/candidate-profile/${filename}`
        );

        displayCandidateProfile(profileData.candidate_profile);


        // 2. EXTRACT SKILLS

        showMessage("Step 2: Extracting resume skills...");

        const analysisData = await fetchAPI(
            `${API_URL}/analyze-resume/${filename}`
        );

        displaySkills(analysisData.skills);


        // 3. JOB MATCHING

        showMessage("Step 3: Calculating job matching score...");

        const matchingData = await fetchAPI(
            `${API_URL}/match-job/${filename}`
        );

        displayMatching(matchingData.matching_result);


        // 4. SKILL GAP ANALYSIS

        showMessage("Step 4: Identifying missing skills...");

        const gapData = await fetchAPI(
            `${API_URL}/skill-gap/${filename}`
        );

        displaySkillGap(gapData.skill_gap_analysis);

        createSkillGapChart(
            matchingData.matching_result,
            gapData.skill_gap_analysis
        );


        // 5. JOB RECOMMENDATIONS

        showMessage("Step 5: Finding suitable jobs...");

        const recommendationData = await fetchAPI(
            `${API_URL}/recommend-jobs/${filename}`
        );

        displayRecommendations(recommendationData.recommended_jobs);


        showMessage("All resume analysis completed successfully!");

    } catch (error) {
        showMessage(error.message, true);

    } finally {
        analyzeButton.disabled = false;
        analyzeButton.textContent = "Analyze Resume";
    }
});
