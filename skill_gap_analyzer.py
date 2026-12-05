
import json

from job_skills_extractor import extract_job_skills


# Learning recommendations
recommendations = {
    "python": "Practice Python programming and problem solving.",
    "machine learning": "Study ML algorithms and build ML projects.",
    "sql": "Learn SQL fundamentals, joins, and database queries.",
    "mongodb": "Practice MongoDB CRUD operations and aggregation.",
    "fastapi": "Build REST APIs using FastAPI.",
    "javascript": "Practice JavaScript fundamentals.",
    "react.js": "Learn React.js components, hooks, and state.",
    "docker": "Practice Docker containerization.",
    "git": "Learn Git commands and version control.",
    "generative ai": "Explore LLMs and build Generative AI applications."
}


def analyze_skill_gap(candidate_skills, job_data):

    candidate_set = {
        skill.lower() for skill in candidate_skills
    }

    required_skills = job_data["required_skills"]
    preferred_skills = job_data["preferred_skills"]

    missing_required = [
        skill for skill in required_skills
        if skill.lower() not in candidate_set
    ]

    missing_preferred = [
        skill for skill in preferred_skills
        if skill.lower() not in candidate_set
    ]

    all_missing = missing_required + missing_preferred

    learning_suggestions = []

    for skill in all_missing:

        suggestion = recommendations.get(
            skill.lower(),
            f"Learn and practice {skill}."
        )

        learning_suggestions.append({
            "skill": skill,
            "recommendation": suggestion
        })

    return {
        "missing_required_skills": missing_required,
        "missing_preferred_skills": missing_preferred,
        "learning_suggestions": learning_suggestions
    }


def main():

    # Load candidate profile
    with open("candidate_profile.json", "r", encoding="utf-8") as file:
        candidate = json.load(file)

    candidate_skills = candidate["skills"]

    # Extract job requirements
    job_data = extract_job_skills("job_description.txt")

    # Analyze skill gaps
    result = analyze_skill_gap(candidate_skills, job_data)

    # Display results
    print("\n===== CANDIDATE SKILL GAP ANALYSIS =====")

    print("\nMissing Required Skills:")
    for skill in result["missing_required_skills"]:
        print("-", skill)

    print("\nMissing Preferred Skills:")
    for skill in result["missing_preferred_skills"]:
        print("-", skill)

    print("\nLearning Recommendations:")
    for item in result["learning_suggestions"]:
        print("-", item["skill"], ":", item["recommendation"])

    # Save report
    with open("skill_gap_report.json", "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print("\nSkill gap report saved successfully!")


if __name__ == "__main__":
    main()
