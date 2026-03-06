from django.urls import reverse
from django.contrib.auth import get_user_model
from notes.models import Note
from .common import NotesTestCase
User=get_user_model()
class TestRoutes(NotesTestCase):
    def test_pages_status_code(self):
        test_cases=[
            (self.home_url,self.client,200,'GET'),
            (self.logout_url, self.client, 200, 'POST'),
            (self.signup_url, self.client, 200, 'GET'),
            (self.login_url, self.client, 200, 'GET'),
            (self.list_url, self.author_client, 200, 'GET'),
            (self.success_url, self.author_client, 200, 'GET'),
            (self.add_url, self.author_client, 200, 'GET'),
            (self.detail_url, self.author_client, 200, 'GET'),
            (self.delete_url, self.author_client, 200, 'GET'),
            (self.edit_url, self.author_client, 200, 'GET'),
            (self.detail_url,self.reader_client,404,'GET'),
            (self.edit_url, self.reader_client, 404, 'GET'),
            (self.delete_url, self.reader_client, 404, 'GET'),
            (self.list_url,self.client,302,'GET'),
            (self.detail_url, self.client, 302, 'GET'),
            (self.delete_url, self.client, 302, 'GET'),
            (self.add_url, self.client, 302, 'GET'),
            (self.edit_url, self.client, 302, 'GET'),
            (self.success_url, self.client, 302, 'GET'),
        ]
        for url, client, expected_status, method in test_cases:
            with self.subTest(url=url,client=client,expected_status=expected_status,method=method):
                if method=='GET':
                    response=client.get(url)
                if method=='POST':
                    response=client.post(url)
                self.assertEqual(response.status_code,expected_status)
    def test_redirect(self):
        test_cases=[
            self.success_url,self.edit_url,self.delete_url,
            self.detail_url,self.add_url,self.list_url
        ]
        for url in test_cases:
            with self.subTest(url=url):
                response=self.client.get(url)
                redirect_url=f'{self.login_url}?next={url}'
                self.assertRedirects(response,redirect_url)