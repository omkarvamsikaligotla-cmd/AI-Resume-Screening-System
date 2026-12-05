



import re


def extract_experience(text):

    # Extract Experience section
    pattern = (
        r"\nExperience\s*\n"
        r"(.*?)(?=\nProjects|\nSkills|\nCertifications|\nAwards|\nEducation|$)"
    )

    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not match:
        return []

    lines = [
        line.strip()
        for line in match.group(1).splitlines()
        if line.strip() and line.strip() not in ["•", "-", "–"]
    ]

    # Date pattern
    date_pattern = re.compile(
        r"^(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
        r"[a-z]*\s+\d{4}"
        r"(?:\s*[-–—]\s*(?:Present|Current|"
        r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
        r"[a-z]*\s+\d{4}))?$",
        re.IGNORECASE
    )

    experiences = []
    i = 0

    while i < len(lines):

        # Organization
        organization = lines[i]
        i += 1

        # Skip location
        if i < len(lines) and lines[i].lower() in [
            "visakhapatnam", "remote"
        ]:
            i += 1

        # Role
        role = None

        if i < len(lines) and not date_pattern.match(lines[i]):
            role = lines[i]
            i += 1

        # Duration
        duration = None

        if i < len(lines) and date_pattern.match(lines[i]):
            duration = lines[i]
            i += 1

        # Description
        description = []

        while i < len(lines):

            # Detect next organization
            if (
                i + 3 < len(lines)
                and lines[i + 1].lower() in ["visakhapatnam", "remote"]
                and date_pattern.match(lines[i + 3])
            ):
                break

            if (
                i + 2 < len(lines)
                and not date_pattern.match(lines[i])
                and not date_pattern.match(lines[i + 1])
                and date_pattern.match(lines[i + 2])
            ):
                break

            cleaned = re.sub(r"^[•\-]\s*", "", lines[i])

            if cleaned:
                description.append(cleaned)

            i += 1

        experiences.append({
            "organization": organization,
            "role": role,
            "duration": duration,
            "description": description
        })

    return experiences
