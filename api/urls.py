from django.urls import path
from .views import (
    QuestionListAPIView,
    QuestionDetailAPIView,
    AnswerAPIView,
    AnswerDetailAPIView,
)

urlpatterns = [
    path('questions/', QuestionListAPIView.as_view(), name='questions-list'),
    path('questions/<int:_id>/', QuestionDetailAPIView.as_view(), name='question-detail'),
    path('questions/<int:_id>/answers/', AnswerAPIView.as_view(), name='answer-create'),

    path('answers/<int:_id>/', AnswerDetailAPIView.as_view(), name='answer-detail'),
]
