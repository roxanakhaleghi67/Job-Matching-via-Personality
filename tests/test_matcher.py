"""Tests for the rule-based job matcher."""

from job_matcher_app.matcher import MBTI_JOBS, suggest_jobs


def test_known_type_returns_mapped_jobs():
    assert suggest_jobs("INFJ") == MBTI_JOBS["INFJ"]


def test_lookup_is_case_insensitive():
    assert suggest_jobs("intj") == suggest_jobs("INTJ")


def test_unknown_type_returns_fallback():
    assert suggest_jobs("ZZZZ") == ["Research more about yourself"]


def test_every_mapping_is_a_non_empty_list_of_strings():
    for mbti, jobs in MBTI_JOBS.items():
        assert isinstance(jobs, list) and jobs
        assert all(isinstance(job, str) and job for job in jobs), mbti
