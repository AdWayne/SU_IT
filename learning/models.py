from django.db import models
from django.contrib.auth.models import User

class ProgrammingLanguage(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    difficulty = models.CharField(max_length=20, choices=[
        ('beginner', 'Начальный'),
        ('intermediate', 'Средний'),
        ('advanced', 'Продвинутый'),
    ], verbose_name="Сложность")
    icon = models.CharField(max_length=10, default="💻", verbose_name="Иконка")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Язык программирования"
        verbose_name_plural = "Языки программирования"
        ordering = ['name']

    def __str__(self):
        return self.name

class Lesson(models.Model):
    language = models.ForeignKey(ProgrammingLanguage, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Содержание")
    order = models.IntegerField(default=0, verbose_name="Порядок")
    code_example = models.TextField(blank=True, verbose_name="Пример кода")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Урок"
        verbose_name_plural = "Уроки"
        ordering = ['order']

    def __str__(self):
        return f"{self.language.name} - {self.title}"

class Quiz(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='quizzes')
    question = models.CharField(max_length=300, verbose_name="Вопрос")
    option_a = models.CharField(max_length=200, verbose_name="Вариант A")
    option_b = models.CharField(max_length=200, verbose_name="Вариант B")
    option_c = models.CharField(max_length=200, verbose_name="Вариант C")
    option_d = models.CharField(max_length=200, verbose_name="Вариант D")
    correct_answer = models.CharField(max_length=1, choices=[
        ('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D')
    ], verbose_name="Правильный ответ")

    class Meta:
        verbose_name = "Тест"
        verbose_name_plural = "Тесты"

    def __str__(self):
        return self.question

class UserProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ['user', 'lesson']
        verbose_name = "Прогресс пользователя"
        verbose_name_plural = "Прогресс пользователей"
