

import json

from job_skills_extractor import extract_job_skills


def match_resume_with_job():

    # 1. Load candidate profile
    with open("candidate_profile.json", "r", encoding="utf-8") as file:
        candidate = json.load(file)

    resume_skills = candidate["skills"]

    # 2. Extract job skills
    job_skills = extract_job_skills("job_description.txt")

    required_skills = job_skills["required_skills"]
    preferred_skills = job_skills["preferred_skills"]

    # 3. Convert skills to lowercase sets
    resume_set = {skill.lower() for skill in resume_skills}

    required_set = {skill.lower() for skill in required_skills}
    preferred_set = {skill.lower() for skill in preferred_skills}

    # 4. Find matched and missing skills
    matched_required = required_set.intersection(resume_set)
    missing_required = required_set - resume_set

    matched_preferred = preferred_set.intersection(resume_set)
    missing_preferred = preferred_set - resume_set

    # 5. Calculate match percentage
    if required_set:
        match_percentage = (
            len(matched_required) / len(required_set)
        ) * 100
    else:
        match_percentage = 0

    # 6. Prepare evaluation report
    report = {
        "candidate_skills": resume_skills,

        "matched_required_skills": [
            skill for skill in required_skills
            if skill.lower() in matched_required
        ],

        "missing_required_skills": [
            skill for skill in required_skills
            if skill.lower() in missing_required
        ],

        "matched_preferred_skills": [
            skill for skill in preferred_skills
            if skill.lower() in matched_preferred
        ],

        "missing_preferred_skills": [
            skill for skill in preferred_skills
            if skill.lower() in missing_preferred
        ],

        "required_skill_match_percentage": round(match_percentage, 2)
    }

    # 7. Save report into JSON file
    with open("evaluation_report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    # 8. Display results
    print("\n===== CANDIDATE EVALUATION REPORT =====")

    print("\nRequired Skill Match:",
          report["required_skill_match_percentage"], "%")

    print("\nMatched Required Skills:",
          report["matched_required_skills"])

    print("\nMissing Required Skills:",
          report["missing_required_skills"])

    print("\nMatched Preferred Skills:",
          report["matched_preferred_skills"])

    print("\nMissing Preferred Skills:",
          report["missing_preferred_skills"])

    print("\nEvaluation report saved successfully!")


if __name__ == "__main__":
    match_resume_with_job()
