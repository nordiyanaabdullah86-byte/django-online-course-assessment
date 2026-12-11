from django.db import models
from django.utils.timezone import now


class Question(models.Model):
    """Exam question associated with a Lesson."""

    lesson = models.ForeignKey('Lesson', on_delete=models.CASCADE)
    question_text = models.CharField(max_length=500)
    grade = models.IntegerField(default=50)

    def __str__(self):
        return f"Question: {self.question_text}"

    def is_get_score(self, selected_ids):
        """Return True if selected choice IDs match all correct choices for this question."""
        all_answers = self.choice_set.filter(is_correct=True).count()
        selected_correct = self.choice_set.filter(is_correct=True, id__in=selected_ids).count()
        if all_answers == selected_correct and selected_correct == len(selected_ids):
            return True
        return False


class Choice(models.Model):
    """Answer option for a Question."""

    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=250)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.choice_text


class Submission(models.Model):
    """Learner submission linking an Enrollment to selected Choice items."""

    enrollment = models.ForeignKey('Enrollment', on_delete=models.CASCADE)
    choices = models.ManyToManyField(Choice)
    submitted_at = models.DateTimeField(default=now)

    def __str__(self):
        return f"Submission {self.id} - {self.enrollment}"
