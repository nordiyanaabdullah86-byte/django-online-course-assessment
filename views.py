from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from .models import Course, Enrollment, Submission


def extract_answers(request):
    submitted_answers = []
    for key in request.POST:
        if key.startswith('choice'):
            value = request.POST[key]
            choice_id = int(value)
            submitted_answers.append(choice_id)
    return submitted_answers


def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    user = request.user
    enrollment = Enrollment.objects.get(user=user, course=course)

    submission = Submission.objects.create(enrollment=enrollment)
    selected_ids = extract_answers(request)
    submission.choices.set(selected_ids)
    submission.save()

    return redirect(
        reverse(
            'onlinecourse:show_exam_result',
            args=(course.id, submission.id),
        )
    )


def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    selected_ids = list(submission.choices.values_list('id', flat=True))

    total_score = 0
    max_score = 0
    for lesson in course.lesson_set.all():
        for question in lesson.question_set.all():
            max_score += question.grade
            if question.is_get_score(selected_ids):
                total_score += question.grade

    percentage = int((total_score / max_score) * 100) if max_score > 0 else 0

    context = {
        'course': course,
        'submission': submission,
        'selected_ids': selected_ids,
        'grade': total_score,
        'max_score': max_score,
        'score': percentage,
    }
    return render(request, 'onlinecourse/exam_result_bootstrap.html', context)
