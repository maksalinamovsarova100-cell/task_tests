import pytest

from src.models import Task


def test_valid_task():
    task = Task("Learn Python")
    assert task.validate() is True


def test_empty_title():
    task = Task("")

    with pytest.raises(ValueError):
        task.validate()


def test_short_title():
    task = Task("Hi")

    with pytest.raises(ValueError):
        task.validate()


def test_completed_default():
    task = Task("Task")
    assert task.completed is False
