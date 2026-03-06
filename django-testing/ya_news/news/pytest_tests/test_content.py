import pytest
from news.forms import CommentForm
from django.conf import settings
from django.urls import reverse
pytestmark=pytest.mark.django_db
def test_authorized_client_has_form(author_client, news):
    url = reverse('news:detail', args=(news.id, ))
    response = author_client.get(url)
    assert 'form' in response.context
    assert type(response.context['form']) == CommentForm
def test_not_authorized_client_hast_form(client,news):
    url=reverse('news:detail',args=(news.id,))
    response=client.get(url)
    assert 'form' not in response.context
def test_comment_order(client,news,comments_10):
    url=reverse('news:detail',args=(news.id,))
    response=client.get(url)
    comments=response.context['news'].comment_set.all()
    comments_created=[com.created for com in comments]
    assert comments_created==sorted(comments_created)
    
