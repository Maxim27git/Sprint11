import pytest
from django.urls import reverse
from news.models import Comment
from random import choice
from news.forms import BAD_WORDS
pytestmark=pytest.mark.django_db
def test_anonymous_cant_create_comment(client,news):
    count_of_comment=Comment.objects.count()
    url=reverse('news:detail',args=(news.id,))
    data={'text':'Текст комментария'}
    client.post(url,data=data)
    assert Comment.objects.count()==count_of_comment
def test_author_can_create_comment(author_client,news,author):
    Comment.objects.all().delete()
    assert Comment.objects.count()==0
    url=reverse('news:detail',args=(news.id,))
    data={'text':'текст комментария'}
    author_client.post(url,data=data)
    assert Comment.objects.count()==1
    comment=Comment.objects.get()
    assert comment.author==author
    assert comment.text==data['text']
    assert comment.news==news
def test_reader_cant_edit_comment(reader_client,comment):
    count_of_comments=Comment.objects.count()
    data={'text': 'Измененный текст'}
    url=reverse('news:edit',args=(comment.id,))
    response=reader_client.post(url,data=data)
    unchanged_comment=Comment.objects.get(id=comment.id)
    assert count_of_comments==Comment.objects.count()
    assert unchanged_comment.text==comment.text
    assert unchanged_comment.author == comment.author
    assert unchanged_comment.news == comment.news
def test_author_can_edit_comment(author_client,comment):
    count_of_comments=Comment.objects.count()
    data={'text':'Измененный текст'}
    url=reverse('news:edit',args=(comment.id,))
    response=author_client.post(url,data=data)
    unchanged_comment=Comment.objects.get(id=comment.id)
    assert Comment.objects.count()==count_of_comments
    assert unchanged_comment.author==comment.author
    assert unchanged_comment.text==data['text']
    assert unchanged_comment.news==comment.news
def test_reader_cant_delete_comment(reader_client,comment):
    count_of_comments=Comment.objects.count()
    url=reverse('news:delete',args=(comment.id,))
    response=reader_client.post(url)
    unchanged_of_comment=Comment.objects.get(id=comment.id)
    assert count_of_comments==Comment.objects.count()
    assert unchanged_of_comment.author==comment.author
    assert unchanged_of_comment.text==comment.text
    assert unchanged_of_comment.news==comment.news
def test_author_can_delete_comment(author_client,comment):
    count_of_comments=Comment.objects.count()
    url=reverse('news:delete',args=(comment.id,))
    response=author_client.post(url)
    assert Comment.objects.count()==count_of_comments-1
def test_create_comment_with_BADWORDS(author_client,news):
    Comment.objects.all().delete()
    assert Comment.objects.count()==0
    url=reverse('news:detail',args=(news.id,))
    data={'text':choice(BAD_WORDS)}
    response=author_client.post(url,data)
    assert Comment.objects.count()==0

