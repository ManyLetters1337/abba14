import uuid

from django.db import models


class Question(models.Model):
    text = models.TextField(verbose_name='Question Text')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')

    def __str__(self):
        return f"Question #{self.id}: {self.text}"

class Answer(models.Model):
    question_id = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    user_id = models.UUIDField(default=uuid.uuid4, verbose_name='User ID')
    text = models.TextField(verbose_name='Answer Text')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')

    def __str__(self):
        return f"Answer #{self.id}: {self.text}"
