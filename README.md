# Personality-Based Job Matcher

Suggests job families from an MBTI personality type with a small, readable rule table.

## What it does

`job_matching_via_personality.py` maps a few MBTI types to example roles and returns a
generic prompt for unknown types.

```python
from job_matching_via_personality import suggest_jobs

print(suggest_jobs("INFJ"))
# -> ["Counselor", "Teacher"]
```

## Requirements

Python 3.9+. The module uses only the standard library, so there is nothing to install.

## Notes and limitations

- Only four of the sixteen MBTI types are covered so far.
- MBTI-based matching is a heuristic, not a validated career-assessment instrument.

## Status

Single-module prototype. Planned work: cover all 16 types, add a short questionnaire, and
score matches instead of returning a flat list.

## License

No license file is present yet. Until one is added, the default copyright applies.
