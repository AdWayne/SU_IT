from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('languages/', views.languages_list, name='languages_list'),
    path('language/<int:pk>/', views.language_detail, name='language_detail'),
    path('lesson/<int:pk>/', views.lesson_detail, name='lesson_detail'),
    path('lesson/<int:lesson_pk>/quiz/', views.quiz_submit, name='quiz_submit'),
    path('lesson/<int:lesson_pk>/complete/', views.mark_complete, name='mark_complete'),
]