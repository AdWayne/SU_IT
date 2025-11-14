from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import ProgrammingLanguage, Lesson, Quiz, UserProgress


def index(request):
    languages = ProgrammingLanguage.objects.all()
    context = {
        'languages': languages,
        'total_languages': languages.count(),
    }
    return render(request, 'learning/index.html', context)


def languages_list(request):
    languages = ProgrammingLanguage.objects.all()
    return render(request, 'learning/languages.html', {'languages': languages})


def language_detail(request, pk):
    language = get_object_or_404(ProgrammingLanguage, pk=pk)
    lessons = language.lessons.all()

    progress = {}
    if request.user.is_authenticated:
        user_progress = UserProgress.objects.filter(user=request.user, lesson__language=language)
        progress = {up.lesson_id: up.completed for up in user_progress}

    context = {
        'language': language,
        'lessons': lessons,
        'progress': progress,
    }
    return render(request, 'learning/language_detail.html', context)


def lesson_detail(request, pk):
    lesson = get_object_or_404(Lesson, pk=pk)
    quizzes = lesson.quizzes.all()

    is_completed = False
    if request.user.is_authenticated:
        is_completed = UserProgress.objects.filter(
            user=request.user, lesson=lesson, completed=True
        ).exists()

    context = {
        'lesson': lesson,
        'quizzes': quizzes,
        'is_completed': is_completed,
    }
    return render(request, 'learning/lesson_detail.html', context)


@login_required
def quiz_submit(request, lesson_pk):
    if request.method != 'POST':
        return redirect('lesson_detail', pk=lesson_pk)

    lesson = get_object_or_404(Lesson, pk=lesson_pk)
    quizzes = lesson.quizzes.all()

    correct_count = 0
    total = quizzes.count()

    for quiz in quizzes:
        user_answer = request.POST.get(f'quiz_{quiz.id}')
        if user_answer == quiz.correct_answer:
            correct_count += 1

    if correct_count == total and total > 0:
        UserProgress.objects.update_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'completed': True, 'completed_at': timezone.now()}
        )
        messages.success(request, f'Поздравляем! Вы правильно ответили на все {total} вопросов!')
    else:
        messages.info(request, f'Вы ответили правильно на {correct_count} из {total} вопросов.')

    return redirect('lesson_detail', pk=lesson_pk)


@login_required
def mark_complete(request, lesson_pk):
    if request.method == 'POST':
        lesson = get_object_or_404(Lesson, pk=lesson_pk)
        UserProgress.objects.update_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'completed': True, 'completed_at': timezone.now()}
        )
        messages.success(request, 'Урок отмечен как завершенный!')
    return redirect('lesson_detail', pk=lesson_pk)