from django.contrib import admin
from .models import ProgrammingLanguage, Lesson, Quiz, UserProgress

@admin.register(ProgrammingLanguage)
class ProgrammingLanguageAdmin(admin.ModelAdmin):
    list_display = ['name', 'difficulty', 'created_at']
    list_filter = ['difficulty']
    search_fields = ['name']

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'language', 'order', 'created_at']
    list_filter = ['language']
    search_fields = ['title', 'content']
    ordering = ['language', 'order']

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['question', 'lesson', 'correct_answer']
    list_filter = ['lesson__language']
    search_fields = ['question']

@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'completed', 'completed_at']
    list_filter = ['completed', 'lesson__language']
    search_fields = ['user__username']
