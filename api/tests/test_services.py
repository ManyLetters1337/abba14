import pytest
from .. import services

@pytest.mark.django_db
def test_create_and_get_question():
    question = services.create_question("Test question")
    assert question.text == "Test question"

    fetched = services.get_question(question.id)
    assert fetched.id == question.id

@pytest.mark.django_db
def test_delete_question():
    question = services.create_question("Delete me")
    services.delete_question(question.id)
    with pytest.raises(Exception):
        services.get_question(question.id)