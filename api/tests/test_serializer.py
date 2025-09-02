import pytest
from uuid import uuid4
from ..serializers import AnswerSerializer, QuestionSerializer
from ..models import Question

@pytest.mark.parametrize("text", ["Question Text", "  valid  "])
def test_question_serializer_valid(text):
    serializer = QuestionSerializer(data={"text": text})
    assert serializer.is_valid()

def test_question_serializer_invalid():
    serializer = QuestionSerializer(data={"text": "   "})
    assert not serializer.is_valid()

@pytest.mark.django_db
def test_answer_serializer_valid():
    question = Question.objects.create(text="Test")
    serializer = AnswerSerializer(data={
        "text": "Answer Text",
        "user_id": str(uuid4()),
        "question_id": question.id,
    })
    assert serializer.is_valid()

@pytest.mark.django_db
def test_answer_serializer_invalid_user():
    question = Question.objects.create(text="Test")
    serializer = AnswerSerializer(data={
        "text": "Answer Text",
        "user_id": str("241414141"),
        "question_id": question.id,
    })
    assert not serializer.is_valid()
