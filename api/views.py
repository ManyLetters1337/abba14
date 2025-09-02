import logging

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from . import services
from .serializers import AnswerSerializer, QuestionSerializer


_logger = logging.getLogger(__name__)

class QuestionListAPIView(APIView):

    def get(self, request) -> Response:
        """
        Get Question list
        :param request:
        :return: response object
        """
        questions = services.get_questions_list()
        _logger.debug(f'Getting {len(questions)} questions')
        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)

    def post(self, request) -> Response:
        """
        Create Question from request data
        :param request:
        :return: response object
        """
        serializer = QuestionSerializer(data=request.data)

        if serializer.is_valid():
            question = services.create_question(serializer.validated_data['text'])
            _logger.debug(f"Created question {serializer.validated_data['text']}")
            return Response(QuestionSerializer(question).data, status=status.HTTP_201_CREATED)

        _logger.error(f'Error creating question {serializer.errors}')
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class QuestionDetailAPIView(APIView):

    def get(self, request, _id: int) -> Response:
        """
        Get question by id
        :param request:
        :param _id:
        :return:
        """
        question = services.get_question(_id)
        _logger.debug(f'Getting question {question}')
        return Response(QuestionSerializer(question).data)

    def delete(self, request, _id: int) -> Response:
        """
        Delete question by id
        :param request:
        :param _id:
        :return:
        """
        services.delete_question(_id)
        _logger.debug(f'Delete question with id {_id}')
        return Response(status=status.HTTP_204_NO_CONTENT)


class AnswerAPIView(APIView):
    def post(self, request, _id: int) -> Response:
        """
        Create Answer from request data
        :param _id:
        :param request:
        :return:
        """
        question = services.get_question(_id)
        _logger.debug(f'Getting question {question}')
        serializer = AnswerSerializer(data=request.data)

        if serializer.is_valid():
            answer = services.create_answer(serializer.validated_data['text'], serializer.validated_data['user_id'],
                                            question.id)
            _logger.debug(f'Created answer {serializer.data} for question {question}')
            return Response(AnswerSerializer(answer).data, status=status.HTTP_201_CREATED)

        _logger.error(f'Error creating answer {serializer.errors}')
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AnswerDetailAPIView(APIView):
    def get(self, request, _id: int) -> Response:
        """
        Get answer by id
        :param request:
        :param _id:
        :return:
        """
        answer = services.get_answer(_id)
        _logger.debug(f'Getting answer {answer}')
        return Response(AnswerSerializer(answer).data)

    def delete(self, request, _id: int) -> Response:
        """
        Delete answer by id
        :param request:
        :param _id:
        :return:
        """
        services.delete_answer(_id)
        _logger.debug(f'Delete answer with id {_id}')
        return Response(status=status.HTTP_204_NO_CONTENT)