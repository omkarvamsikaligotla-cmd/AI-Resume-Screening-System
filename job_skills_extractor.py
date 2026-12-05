
import re


def extract_job_skills(file_path):

    # Read the job description
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    # Extract required skills
    required_match = re.search(
        r"Required Skills:\s*(.*?)(?=\n\s*Preferred Skills:|\Z)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    # Extract preferred skills
    preferred_match = re.search(
        r"Preferred Skills:\s*(.*?)(?=\n\s*Education:|\Z)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    required_skills = []
    preferred_skills = []

    if required_match:
        required_skills = [
            re.sub(r"^[\s•\-*]+", "", line).strip()
            for line in required_match.group(1).splitlines()
            if re.sub(r"^[\s•\-*]+", "", line).strip()
        ]

    if preferred_match:
        preferred_skills = [
            re.sub(r"^[\s•\-*]+", "", line).strip()
            for line in preferred_match.group(1).splitlines()
            if re.sub(r"^[\s•\-*]+", "", line).strip()
        ]

    return {
        "required_skills": required_skills,
        "preferred_skills": preferred_skills
    }


# Main program
if __name__ == "__main__":

    file_path = "job_description.txt"

    skills = extract_job_skills(file_path)

    print("\n--- JOB DESCRIPTION SKILLS ---")

    print("\nRequired Skills:")
    for skill in skills["required_skills"]:
        print("-", skill)

    print("\nPreferred Skills:")
    for skill in skills["preferred_skills"]:
        print("-", skill)

    print("\nTotal Required Skills:", len(skills["required_skills"]))
    print("Total Preferred Skills:", len(skills["preferred_skills"]))
