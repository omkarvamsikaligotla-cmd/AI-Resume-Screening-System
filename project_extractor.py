

import re


def extract_projects(text):

    project_keywords = [
        "Smart Timetable AI Assistant",
        "Vehicle Service & Maintenance Reminder System",
        "Phishing Attack Detection",
        "Medi Stream AI",
        "Digital Story Book",
        "Online Shopping System"
    ]

    found_projects = []

    for project in project_keywords:

        if re.search(re.escape(project), text, re.IGNORECASE):
            found_projects.append(project)

    return found_projects
