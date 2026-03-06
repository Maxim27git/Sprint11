import pytest
from http import HTTPStatus
from django.urls import reverse
from pytest_django.asserts import assertRedirects
pytestmark=pytest.mark.django_db

def test_home_url_for_anonymous(client):
     response=client.get(reverse('news:home'))
     assert response.status_code==HTTPStatus.OK
def test_login_url_for_anonymous(client):
     response=client.get(reverse('users:login'))
     assert response.status_code==200

def test_signup_url_for_anonymous(client):
    response = client.get(reverse('users:signup'))
    assert response.status_code == 200


def test_logout_url_for_anonymous(client):
    response = client.post(reverse('users:logout'))
    assert response.status_code == 200
def test_add_url_for_author(author_client,news):
    response=author_client.get(reverse('news:detail',args=(news.id,)))
    assert response.status_code==200
def test_edit_url_for_author(author_client,comment):
    response=author_client.get(reverse('news:edit',args=(comment.id,)))
    assert response.status_code==200
def test_delete_url_for_author(author_client,comment):
    response=author_client.get(reverse('news:delete',args=(comment.id,)))
    assert response.status_code==200
def test_edit_url_for_reader(reader_client,comment):
    response=reader_client.get(reverse('news:edit',args=(comment.id,)))
    assert response.status_code==404
def test_delete_url_for_reader(reader_client,comment):
    response=reader_client.get(reverse('news:delete',args=(comment.id,)))
    assert response.status_code==404
def test_edit_url_for_anonymouys(client,comment):
    response=client.get(reverse('news:edit',args=(comment.id,)))
    assert response.status_code==302
def test_delete_url_for_anonymous(client,comment):
    response=client.get(reverse('news:delete',args=(comment.id,)))
    assert response.status_code==302
def test_redirect_edit_url_for_anonymous(client,comment):
    edit_url=reverse('news:edit',args=(comment.id,))
    response=client.get(edit_url)
    login_url=reverse('users:login')
    assertRedirects(response,f"{login_url}?next={edit_url}")

def test_home_url_for_author(author_client):
    response = author_client.get(reverse('news:home'))
    assert response.status_code == HTTPStatus.OK