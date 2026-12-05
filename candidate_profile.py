


from resume_parser import extract_resume_text
from skills_extractor import extract_skills
from education_extractor import extract_education
from experience_extractor import extract_experience
from project_extractor import extract_projects


def generate_candidate_profile(file_path):

    resume_text = extract_resume_text(file_path)

    if not resume_text or not resume_text.strip():
        raise ValueError("Could not extract text from resume.")

    candidate = {
        "skills": extract_skills(resume_text),
        "education": extract_education(resume_text),
        "experience": extract_experience(resume_text),
        "projects": extract_projects(resume_text)
    }

    return candidate
