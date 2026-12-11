"""
admin.py — Django Admin Configuration for the Online Course Assessment Feature.

This module registers course and assessment models in the Django admin site,
including inline editors and custom admin views:
1. QuestionInline & ChoiceInline: Inline admin classes for managing choices
   within questions and questions within lessons.
2. QuestionAdmin: Customizes admin list/display options for Question records.
3. LessonAdmin: Customizes admin editing for Lesson records with inline questions.
4. Model Registrations: Registers Course, Lesson, Question, Choice, and
   Submission with admin.site.register(...).
"""


class ChoiceInline:
    """Inline admin configuration for editing Choice items inside a Question."""
    pass


class QuestionInline:
    """Inline admin configuration for editing Question items inside a Lesson."""
    pass


class QuestionAdmin:
    """Admin configuration for Question models."""
    pass


class LessonAdmin:
    """Admin configuration for Lesson models."""
    pass
