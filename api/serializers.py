import uuid
from uuid import UUID

from rest_framework import serializers
from .models import Question, Answer


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['id', 'question_id', 'user_id', 'text', 'created_at']
        read_only_fields = ('id', 'created_at')

    def validate_text(self, value: str) -> str:
        """
        Validate Answer text
        :param value: string answer text
        :return:
        """
        if not value.strip():
            raise serializers.ValidationError("Text cannot be empty")
        return value

    def validate_user_id(self, value: str) -> uuid.UUID:
        """
        Validate user ID
        :param value: string user ID
        :return:
        """
        try:
            uuid_obj = UUID(str(value))
        except (ValueError, TypeError):
            raise serializers.ValidationError("Invalid UUID")
        return uuid_obj


class QuestionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'created_at', 'answers']
        read_only_fields = ('id', 'created_at', 'answers')

    def validate_text(self, value: str) -> str:
        """
        Validate Question text
        :param value:
        :return:
        """
        if not value.strip():
            raise serializers.ValidationError("Text cannot be empty")
        return value
