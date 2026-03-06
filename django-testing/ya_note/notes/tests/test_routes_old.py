from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from notes.models import Note
User=get_user_model()
class TestRoutes(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author=User.objects.create_user(username='Автор')
        cls.author_client=cls.client_class()
        cls.author_client.force_login(cls.author)
        cls.other=User.objects.create_user(username='Авторизированный пользователь')
        cls.other_client=cls.client_class()
        cls.other_client.force_login(cls.other)
        cls.note=Note.objects.create(
            title='Тестовая заметка',
            text='Тестовый текст',
            author=cls.author,

        )
    def test_home_url_anonymous(self):
        url=reverse('notes:home')
        response=self.client.get(url)
        self.assertEqual(response.status_code,200)
    def test_login_for_anonymous(self):
        url=reverse('users:login')
        response=self.client.get(url)
        self.assertEqual(response.status_code,200)
    def test_signup_url_for_anonymous(self):
        url=reverse('users:signup')
        response=self.client.get(url)
        self.assertEqual(response.status_code,200)

    def test_logout_url_for_anonymous(self):
        url = reverse("users:logout")
        response = self.client.post(url)
        self.assertEqual(response.status_code, 200)

    def test_notes_url_for_authenticated(self):
        url = reverse("notes:list")
        response = self.other_client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_detail_url_for_authenticated(self):
        url = reverse("notes:detail", args=(self.note.slug,))
        response = self.author_client.get(url)
        self.assertEqual(response.status_code, 200)
    def test_notes_url_for_anonymous(self):
        url = reverse("notes:list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
    def test_success_url_for_anonymous(self):
        url=reverse('notes:success')
        response=self.client.get(url)
        self.assertEqual(response.status_code,302)
    def test_add_url_for_anonymous(self):
        url=reverse('notes:add')
        response=self.client.get(url)
        self.assertEqual(response.status_code,302)

    def test_detail_url_for_anonymous(self):
        url = reverse('notes:detail', args=(self.note.slug,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

    # страница просмотра заметки

    def test_edit_url_for_anonymous(self):
        url = reverse('notes:edit', kwargs={'slug':self.note.slug})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

    # страница редактирования заметки

    def test_delete_url_anonymous(self):
        url = reverse('notes:delete', kwargs={'slug': self.note.slug})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

    def test_success_url_authenticated(self):
        url = reverse('notes:success')
        response = self.author_client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_add_url_authenticated(self):
        url = reverse('notes:add')
        response = self.author_client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_edit_url_authenticated(self):
        url = reverse('notes:edit', args=(self.note.slug,))
        response = self.author_client.get(url)
        self.assertEqual(response.status_code, 200)