"""
views.py — Exam Submission and Result Evaluation Views for OnlineCourse.

This module implements the views that handle learner exam submissions and
grade calculation:
1. submit: Processes submitted choice IDs for a course enrollment, creates a
   Submission record, and redirects to the exam result view.
2. show_exam_result: Retrieves a submission and course questions, calculates
   the earned score vs. total possible grade, and renders the result template.
"""


def submit(request, course_id):
    """Handle POSTed exam answers for a course enrollment and save a Submission."""
    pass


def show_exam_result(request, course_id, submission_id):
    """Evaluate a Submission against course questions and render the exam result page."""
    pass
