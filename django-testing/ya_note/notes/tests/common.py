from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from notes.models import Note
User=get_user_model()
class NotesTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author=User.objects.create_user(username='Автор')
        cls.author_client=cls.client_class()
        cls.author_client.force_login(cls.author)
        cls.reader=User.objects.create_user(username='Читатель')
        cls.reader_client=cls.client_class()
        cls.reader_client.force_login(cls.reader)
        cls.note=Note.objects.create(
            title='Тестовая заметка',
            text='Тестовый текст',
            author=cls.author
        )
        cls.home_url=reverse('notes:home')
        cls.list_url=reverse('notes:list')
        cls.signup_url=reverse('users:signup')
        cls.logout_url=reverse('users:logout')
        cls.login_url=reverse('users:login')
        cls.success_url=reverse('notes:success')
        cls.add_url = reverse("notes:add")
        cls.detail_url=reverse('notes:detail', args=(cls.note.slug,))
        cls.delete_url=reverse('notes:delete', args=(cls.note.slug,))
        cls.edit_url = reverse('notes:edit', args=(cls.note.slug,))
