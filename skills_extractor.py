
import re


def extract_skills(resume_text):

    skills_list = [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "HTML",
        "CSS",
        "React",
        "Node.js",
        "Express.js",
        "MongoDB",
        "MySQL",
        "Machine Learning",
        "Deep Learning",
        "Generative AI",
        "LangChain",
        "LangGraph",
        "LLMs",
        "RAG",
        "AI Agents",
        "Docker",
        "Git",
        "GitHub",
        "Streamlit",
        "SQL"
    ]

    extracted_skills = []

    for skill in skills_list:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, resume_text, re.IGNORECASE):
            extracted_skills.append(skill)

    return extracted_skills

