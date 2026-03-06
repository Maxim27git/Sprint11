import pytest
from django.test import Client
from django.utils import timezone
from django.contrib.auth import get_user_model
from news.models import News,Comment
from datetime import timedelta
User=get_user_model()
@pytest.fixture
def author():
    return User.objects.create(username='Автор')
@pytest.fixture
def author_client(author):
    client=Client()
    client.force_login(author)
    return client
@pytest.fixture
def reader():
    return User.objects.create(username='Читатель')
@pytest.fixture
def reader_client(reader):
    client=Client()
    client.force_login(reader)
    return client
@pytest.fixture
def news():
    news=News.objects.create(
        title='Тестовая новость',
        text='Текст тестовой новости '
    )
    return news
@pytest.fixture
def comment(author,news):
    comment=Comment.objects.create(
        news=news,
        author=author,
        text='Тестовый комментарий'
    )
    return comment
@pytest.fixture
def comments_10(author,news):
    now=timezone.now()
    for i in range(10):
        comment=Comment.objects.create(
            news=news,
            author=author,
            text=f'Тест+{i}'
            )
        comment.created=now+timedelta(days=i)
        comment.save()


