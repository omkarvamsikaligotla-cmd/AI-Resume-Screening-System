
import json

from job_skills_extractor import extract_job_skills


def calculate_match(candidate_skills, job_skills):

    candidate_set = {
        skill.lower() for skill in candidate_skills
    }

    required_skills = job_skills["required_skills"]
    preferred_skills = job_skills["preferred_skills"]

    required_set = {skill.lower() for skill in required_skills}
    preferred_set = {skill.lower() for skill in preferred_skills}

    matched_required = required_set.intersection(candidate_set)
    matched_preferred = preferred_set.intersection(candidate_set)

    required_score = (
        len(matched_required) / len(required_set) * 100
        if required_set else 0
    )

    preferred_score = (
        len(matched_preferred) / len(preferred_set) * 100
        if preferred_set else 0
    )

    # Weighted final score
    final_score = (
        0.8 * required_score +
        0.2 * preferred_score
    )

    return {
        "required_match": round(required_score, 2),
        "preferred_match": round(preferred_score, 2),
        "final_score": round(final_score, 2),
        "matched_required_skills": [
            skill for skill in required_skills
            if skill.lower() in matched_required
        ],
        "matched_preferred_skills": [
            skill for skill in preferred_skills
            if skill.lower() in matched_preferred
        ]
    }


def rank_candidates():

    # Load candidate profile
    with open("candidate_profile.json", "r", encoding="utf-8") as file:
        candidate = json.load(file)

    # Extract job requirements
    job_data = extract_job_skills("job_description.txt")

    # Calculate candidate score
    result = calculate_match(
        candidate["skills"],
        job_data
    )

    # Create ranking report
    candidates = [{
        "name": candidate.get("name", "Candidate 1"),
        **result
    }]

    # Sort candidates by final score
    candidates.sort(
        key=lambda item: (
            item["final_score"],
            item["required_match"]
        ),
        reverse=True
    )

    # Assign ranks
    for index, item in enumerate(candidates, start=1):
        item["rank"] = index

    # Display results
    print("\n===== RESUME RANKING REPORT =====")

    for item in candidates:

        print("\nRank:", item["rank"])
        print("Candidate:", item["name"])
        print("Required Match:", item["required_match"], "%")
        print("Preferred Match:", item["preferred_match"], "%")
        print("Final Score:", item["final_score"], "%")

        print("Matched Required Skills:",
              item["matched_required_skills"])

        print("Matched Preferred Skills:",
              item["matched_preferred_skills"])

    # Save report
    with open("ranking_report.json", "w", encoding="utf-8") as file:
        json.dump(candidates, file, indent=4)

    print("\nRanking report saved successfully!")


if __name__ == "__main__":
    rank_candidates()
