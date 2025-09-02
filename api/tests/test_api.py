from uuid import uuid4

import pytest
from rest_framework import status
from django.urls import reverse
from ..models import Question


@pytest.mark.django_db
class TestQuestionsAPI:

    def test_get_question_list(self, client):
        url = reverse('questions-list')
        response = client.get(url)
        assert response.status_code == status.HTTP_200_OK

    def test_create_question(self, client):
        url = reverse('questions-list')
        data = {"text": "Новый вопрос"}
        response = client.post(url, data, format='json')
        assert response.status_code == status.HTTP_201_CREATED

@pytest.mark.django_db
class TestAnswersAPI:

    def test_create_answer(self, client):
        question = Question.objects.create(text="Вопрос для ответа")
        url = reverse('answer-create', kwargs={'_id': question.id})
        data = {"text": "Ответ", "user_id": str(uuid4()), "question_id": question.id}
        response = client.post(url, data, format='json')
        assert response.status_code == status.HTTP_201_CREATED
