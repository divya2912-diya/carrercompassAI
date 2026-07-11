AVAILABLE_SKILLS = [
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "SQL",
    "Machine Learning",
    "React",
    "Docker",
    "Cloud",
    "Git"
]

def get_career_suggestions(skills):
    """
    Returns career suggestions based on user selected skills.
    """
    suggestions = []
    
    if "Python" in skills:
        suggestions.append("✔ AI Engineer")
        suggestions.append("✔ Data Scientist")
        suggestions.append("✔ Backend Developer")

    if "Java" in skills:
        suggestions.append("✔ Java Developer")

    if "React" in skills:
        suggestions.append("✔ Frontend Developer")

    if "Docker" in skills:
        suggestions.append("✔ DevOps Engineer")
        
    return suggestions

def get_recommended_courses():
    """
    Returns lists of recommended courses.
    """
    return [
        "Data Structures",
        "System Design",
        "Docker Basics",
        "AWS Cloud Practitioner"
    ]

def get_interview_questions():
    """
    Returns lists of practice interview questions.
    """
    return [
        "Explain OOP Concepts.",
        "What is Docker?",
        "Difference between List and Tuple?",
        "Explain REST APIs."
    ]
