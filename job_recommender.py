

import json
import os


def recommend_jobs(candidate_skills):

    candidate_set = {
        skill.lower() for skill in candidate_skills
    }

    job_folder = "job_listings"

    recommendations = []

    # Check whether job listings folder exists
    if not os.path.isdir(job_folder):
        raise FileNotFoundError("job_listings folder not found!")

    # Read job listings
    for filename in os.listdir(job_folder):

        if filename.endswith(".json"):

            file_path = os.path.join(job_folder, filename)

            with open(file_path, "r", encoding="utf-8") as file:
                job = json.load(file)

            required_skills = job["required_skills"]
            preferred_skills = job["preferred_skills"]

            required_set = {
                skill.lower() for skill in required_skills
            }

            preferred_set = {
                skill.lower() for skill in preferred_skills
            }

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

            final_score = (
                0.8 * required_score +
                0.2 * preferred_score
            )

            recommendations.append({

                "job_title": job["job_title"],
                "company": job["company"],

                "required_match": round(required_score, 2),
                "preferred_match": round(preferred_score, 2),
                "final_score": round(final_score, 2),

                "matched_required_skills": [
                    skill for skill in required_skills
                    if skill.lower() in matched_required
                ],

                "missing_required_skills": [
                    skill for skill in required_skills
                    if skill.lower() not in candidate_set
                ]

            })

    # Sort by highest matching score
    recommendations.sort(
        key=lambda item: item["final_score"],
        reverse=True
    )

    return recommendations


def main():

    # Load actual candidate profile
    with open("candidate_profile.json", "r", encoding="utf-8") as file:
        candidate = json.load(file)

    candidate_skills = candidate["skills"]

    # Generate recommendations
    results = recommend_jobs(candidate_skills)

    candidate_name = candidate.get("name", "Candidate 1")

    print("\n===== INTELLIGENT JOB RECOMMENDATIONS =====")
    print("\nCandidate:", candidate_name)

    for index, job in enumerate(results, start=1):

        print("\nRecommendation Rank:", index)
        print("Job:", job["job_title"])
        print("Company:", job["company"])

        print("Required Match:", job["required_match"], "%")
        print("Preferred Match:", job["preferred_match"], "%")
        print("Final Match Score:", job["final_score"], "%")

        print("Matched Required Skills:",
              job["matched_required_skills"])

        print("Missing Required Skills:",
              job["missing_required_skills"])

    # Save recommendations
    with open("job_recommendations.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nJob recommendations saved successfully!")


if __name__ == "__main__":
    main()
