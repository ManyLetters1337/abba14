from typing import List

from django.shortcuts import get_object_or_404
from .models import Answer, Question
from uuid import UUID

def create_question(text: str) -> Question:
    """
    Create question
    :param text: question text
    :return: Question instance
    """
    return Question.objects.create(text=text)

def get_question(_id: int) -> Question:
    """
    Get question by id
    :param _id: question id
    :return: Question instance
    """
    return get_object_or_404(Question, id=_id)

def get_questions_list() -> List[Question]:
    """
    Get all questions
    :return:
    """
    return Question.objects.all()

def delete_question(_id: int) -> None:
    """
    Delete question by id
    :param _id: question id
    :return: None
    """
    question = get_object_or_404(Question, id=_id)
    question.delete()

def create_answer(text: str, user_id: UUID, question_id: int) -> Answer:
    """
    Create answer for question
    :param text: question text
    :param question_id: question id
    :param user_id: user uuid
    :return: Answer instance
    """
    question = get_object_or_404(Question, id=question_id)
    return Answer.objects.create(question_id=question, text=text, user_id=user_id)

def get_answer(answer_id: int) -> Answer:
    """
    Get answer by id
    :param answer_id: answer id
    :return: Answer instance
    """
    return get_object_or_404(Answer, id=answer_id)

def delete_answer(answer_id: int) -> None:
    """
    Delete answer by id
    :param answer_id: answer id
    :return: None
    """
    answer = get_object_or_404(Answer, id=answer_id)
    answer.delete()