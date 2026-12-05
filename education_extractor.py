

import re


def extract_education(text):

    education = {}

    # Extract degree
    degree_pattern = r"\b(B\.?Tech|M\.?Tech|B\.?E\.?|M\.?E\.?|MBA|BCA|MCA|B\.?Sc|M\.?Sc)\b"

    degree = re.findall(degree_pattern, text, re.IGNORECASE)

    education["Degree"] = list(set(degree))

    # Extract CGPA
    cgpa_pattern = r"CGPA\s*[:\-]?\s*(\d+(?:\.\d+)?)"

    cgpa = re.findall(cgpa_pattern, text, re.IGNORECASE)

    education["CGPA"] = cgpa

    # Extract graduation year range
    year_pattern = r"\b(20\d{2})\s*[-–]\s*(20\d{2})\b"

    years = re.findall(year_pattern, text)

    education["Graduation Period"] = years

    return education
