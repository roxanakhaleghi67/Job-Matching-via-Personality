# job_matcher_app/matcher.py
MBTI_JOBS = {
    "INTJ": ["Strategist", "Software Engineer"],
    "ENFP": ["Marketing", "Writer"],
    "ISTP": ["Mechanic", "Pilot"],
    "INFJ": ["Counselor", "Teacher"]
}

def suggest_jobs(mbti_type):
    return MBTI_JOBS.get(mbti_type.upper(), ["Research more about yourself"])

# job_matcher_app/README.md
"""
# Personality-Based Job Matcher

Simple rule-based job recommendations using MBTI type.

## Example:
```python
print(suggest_jobs("INFJ"))
```
"""