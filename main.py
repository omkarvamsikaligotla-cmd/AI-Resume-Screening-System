
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import shutil
import uuid

from resume_parser import extract_resume_text
from skills_extractor import extract_skills
from candidate_profile import generate_candidate_profile
from job_skills_extractor import extract_job_skills
from skill_gap_analyzer import analyze_skill_gap
from resume_ranker import calculate_match
from job_recommender import recommend_jobs


# Initialize FastAPI
app = FastAPI(
    title="AI Resume Screening System",
    description="Resume Screening and Intelligent Job Recommendation API",
    version="1.0.0"
)
# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Upload folder
UPLOAD_FOLDER = Path("uploads")
UPLOAD_FOLDER.mkdir(exist_ok=True)


# Common filename validation
def get_resume_path(filename: str):

    if Path(filename).name != filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    file_path = UPLOAD_FOLDER / filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Resume not found. Upload the resume first."
        )

    return file_path


# Home API
@app.get("/")
def home():

    return {
        "message": "Welcome to AI Resume Screening System",
        "status": "Backend is running successfully"
    }


# Health Check API
@app.get("/health")
def health_check():

    return {
        "status": "Healthy"
    }


# Resume Upload API
@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Please select a resume file"
        )

    # Check file extension
    extension = Path(file.filename).suffix.lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed"
        )

    # Generate unique filename
    original_name = Path(file.filename).stem
    unique_filename = (
        f"{original_name}_{uuid.uuid4().hex[:8]}{extension}"
    )

    file_path = UPLOAD_FOLDER / unique_filename

    try:

        # Save uploaded resume
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"File upload failed: {str(error)}"
        )

    finally:
        await file.close()

    return {
        "message": "Resume uploaded successfully",
        "filename": unique_filename
    }


# List Uploaded Resumes API
@app.get("/uploaded-resumes")
def get_uploaded_resumes():

    files = [
        file.name
        for file in UPLOAD_FOLDER.iterdir()
        if file.is_file()
        and file.suffix.lower() in [".pdf", ".docx"]
    ]

    return {
        "total_resumes": len(files),
        "resumes": files
    }


# Resume Analysis API
@app.get("/analyze-resume/{filename}")
def analyze_resume(filename: str):

    file_path = get_resume_path(filename)

    try:

        # Extract resume text
        resume_text = extract_resume_text(str(file_path))

        if not resume_text or not resume_text.strip():

            raise HTTPException(
                status_code=422,
                detail="Could not extract text from resume. The PDF may be scanned."
            )

        # Extract skills
        skills = extract_skills(resume_text)

        return {
            "message": "Resume analyzed successfully",
            "filename": filename,
            "extracted_text_length": len(resume_text),
            "extracted_text": resume_text,
            "skills": skills,
            "total_skills": len(skills)
        }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis failed: {str(error)}"
        )


# Candidate Profile API
@app.get("/candidate-profile/{filename}")
def get_candidate_profile(filename: str):

    file_path = get_resume_path(filename)

    try:

        # Generate candidate profile
        candidate = generate_candidate_profile(str(file_path))

        return {
            "message": "Candidate profile generated successfully",
            "filename": filename,
            "candidate_profile": candidate
        }

    except ValueError as error:

        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Candidate profile generation failed: {str(error)}"
        )


# Job Matching API
@app.get("/match-job/{filename}")
def match_job(filename: str):

    file_path = get_resume_path(filename)

    try:

        # Generate candidate profile
        candidate = generate_candidate_profile(str(file_path))

        # Extract job requirements
        job_data = extract_job_skills("job_description.txt")

        # Calculate matching score
        result = calculate_match(
            candidate["skills"],
            job_data
        )

        return {
            "message": "Job matching completed successfully",
            "filename": filename,
            "candidate_skills": candidate["skills"],
            "job_title": "Python Developer",
            "matching_result": result
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Job matching failed: {str(error)}"
        )


# Skill Gap Analysis API
@app.get("/skill-gap/{filename}")
def get_skill_gap(filename: str):

    file_path = get_resume_path(filename)

    try:

        # Generate candidate profile
        candidate = generate_candidate_profile(str(file_path))

        # Extract job requirements
        job_data = extract_job_skills("job_description.txt")

        # Analyze missing skills
        result = analyze_skill_gap(
            candidate["skills"],
            job_data
        )

        return {
            "message": "Skill gap analysis completed successfully",
            "filename": filename,
            "skill_gap_analysis": result
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Skill gap analysis failed: {str(error)}"
        )


# Resume Ranking API
@app.get("/rank-resume/{filename}")
def rank_resume(filename: str):

    file_path = get_resume_path(filename)

    try:

        # Generate candidate profile
        candidate = generate_candidate_profile(str(file_path))

        # Extract job requirements
        job_data = extract_job_skills("job_description.txt")

        # Calculate matching score
        result = calculate_match(
            candidate["skills"],
            job_data
        )

        return {
            "message": "Resume ranking completed successfully",
            "filename": filename,
            "ranking_result": {
                "rank": 1,
                "candidate_name": candidate.get(
                    "name", "Candidate 1"
                ),
                **result
            }
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Resume ranking failed: {str(error)}"
        )


# Job Recommendation API
@app.get("/recommend-jobs/{filename}")
def get_job_recommendations(filename: str):

    file_path = get_resume_path(filename)

    try:

        # Generate candidate profile
        candidate = generate_candidate_profile(str(file_path))

        # Generate job recommendations
        results = recommend_jobs(candidate["skills"])

        return {
            "message": "Job recommendations generated successfully",
            "filename": filename,
            "recommended_jobs": results
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Job recommendation failed: {str(error)}"
        )





