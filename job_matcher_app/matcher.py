MBTI_JOBS = {
    "INTJ": ["Strategist", "Software Engineer"],
    "ENFP": ["Marketing", "Writer"],
    "ISTP": ["Mechanic", "Pilot"],
    "INFJ": ["Counselor", "Teacher"]
}


def suggest_jobs(mbti_type):
    return MBTI_JOBS.get(mbti_type.upper(), ["Research more about yourself"])
