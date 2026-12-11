"""
models.py — Assessment Data Models for the Django Online Course Application.

This module defines the core database models for the exam/quiz feature:
1. Question: Represents an assessment question linked to a Lesson, including
   question text, point grade, and answer-scoring logic.
2. Choice: Represents an answer option for a Question and tracks whether the
   option is a correct answer (is_correct).
3. Submission: Records a learner's exam attempt by linking an Enrollment to
   the selected Choice records.
"""


class Question(models.Model):
    """Exam question associated with a Lesson."""

    # ForeignKey to Lesson, question text/content, and point grade
    # lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    # question_text = models.CharField(max_length=200)
    # grade = models.IntegerField(default=50)

    def is_get_score(self, selected_ids):
        """Return True if the selected choice IDs match all correct choices for this question."""
        pass


class Choice(models.Model):
    """Answer choice belonging to a Question, with a flag indicating correctness."""

    # ForeignKey to Question, choice text/content, and correctness boolean
    # question = models.ForeignKey(Question, on_delete=models.CASCADE)
    # choice_text = models.CharField(max_length=200)
    # is_correct = models.BooleanField(default=False)
    pass


class Submission(models.Model):
    """Learner exam submission connecting an Enrollment with chosen Choice items."""

    # ForeignKey to Enrollment and ManyToManyField to Choice
    # enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    # choices = models.ManyToManyField(Choice)
    pass
