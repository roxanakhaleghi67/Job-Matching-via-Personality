"""Example usage for the personality-based job matcher.

Run:  python main.py INFJ
"""

import sys

from job_matcher_app.matcher import suggest_jobs


def main() -> None:
    mbti_type = sys.argv[1] if len(sys.argv) > 1 else "INFJ"
    for job in suggest_jobs(mbti_type):
        print(job)


if __name__ == "__main__":
    main()
