

import joblib
import pandas as pd

# Load trained model
model = joblib.load("resume_screening_model.pkl")


def predict_candidate(
    years_experience,
    skills_match_score,
    education_level,
    project_count,
    resume_length,
    github_activity
):

    candidate = pd.DataFrame([{
        "years_experience": years_experience,
        "skills_match_score": skills_match_score,
        "education_level": education_level,
        "project_count": project_count,
        "resume_length": resume_length,
        "github_activity": github_activity
    }])

    prediction = model.predict(candidate)
    probability = model.predict_proba(candidate)

    result = {
        "prediction": (
            "SHORTLISTED" if prediction[0] == 1
            else "NOT SHORTLISTED"
        ),
        "shortlisting_probability": round(
            probability[0][1] * 100, 2
        )
    }

    return result


if __name__ == "__main__":

    years_experience = int(input("Enter years of experience: "))
    skills_match_score = float(input("Enter skills match score (0-100): "))
    education_level = input("Enter education level (High School/Bachelors/Masters/PhD): ")
    project_count = int(input("Enter number of projects: "))
    resume_length = int(input("Enter resume length: "))
    github_activity = int(input("Enter GitHub activity: "))

    result = predict_candidate(
        years_experience,
        skills_match_score,
        education_level,
        project_count,
        resume_length,
        github_activity
    )

    print("\n--- Resume Screening Result ---")
    print("Candidate is likely to be", result["prediction"])
    print("Shortlisting probability:", result["shortlisting_probability"], "%")
