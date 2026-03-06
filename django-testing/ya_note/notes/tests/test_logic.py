from django.contrib.auth import get_user_model
from pytils.translit import slugify
from notes.models import Note
from .common import NotesTestCase
User=get_user_model()
class TestNoteCreation(NotesTestCase):
    def test_slug_empty(self):
        Note.objects.all().delete()
        self.assertEqual(Note.objects.count(),0)
        data={
            'title':'Тест заметка',
            'text':'Тест заметка'
        }
        response=self.author_client.post(self.add_url,data)
        self.assertEqual(response.status_code,302)
        self.assertEqual(Note.objects.count(),1)
        note=Note.objects.get()
        expected_slug=slugify(data['title'])
        self.assertEqual(expected_slug,note.slug)
    def test_not_unique_slug(self):
        self.assertEqual(Note.objects.count(),1)
        slug=self.note.slug
        data={
            'title':'Текст заметка',
            'text':'Текст заметка',
            'slug':slug
         }
        response=self.author_client.post(self.add_url,data)
        self.assertEqual(Note.objects.count(),1)
        self.assertEqual(response.status_code,200)
    def test_authoruzed_user_create_user(self):
        Note.objects.all().delete()
        self.assertEqual(Note.objects.count(),0)
        data={
            'title':'Текст заметка',
            'text':'Текст заметка',
            'slug':'test_slug'
        }
        response=self.author_client.post(self.add_url,data)
        self.assertEqual(Note.objects.count(),1)
        self.assertEqual(response.status_code, 302)
        note=Note.objects.get()
        self.assertEqual(note.title,data['title'])
        self.assertEqual(note.text, data['text'])
        self.assertEqual(note.slug, data['slug'])
        self.assertEqual(note.author, self.author)
    def test_anonymous_user_cannot_create_note(self):
        Note.objects.all().delete()
        self.assertEqual(Note.objects.count(), 0)
        data = {
            'title': 'Текст заметка',
            'text': 'Текст заметка',
            'slug': 'test_slug'
        }
        response = self.client.post(self.add_url, data)
        self.assertEqual(Note.objects.count(), 0)
class TestNoteEditDelete(NotesTestCase):
    def test_author_can_edit_note(self):
        self.assertEqual(Note.objects.count(),1)
        data = {
            'title': 'Редактированный текст',
            'text': 'Редактированнный текс',
            'slug': 'test_slug'
        }
        response = self.author_client.post(self.edit_url, data)
        self.assertEqual(Note.objects.count(), 1)
        self.assertEqual(response.status_code,302)
        note = Note.objects.get()
        self.assertEqual(note.title, data['title'])
        self.assertEqual(note.text, data['text'])
        self.assertEqual(note.slug, data['slug'])
        self.assertEqual(note.author, self.author)
    def test_not_author_cannot_edit_note(self):
        self.assertEqual(Note.objects.count(),1)
        data = {
            'title': 'Редактированный текст',
            'text': 'Редактированнный текс',
            'slug': 'test_slug'
        }
        response=self.reader_client.post(self.edit_url,data)
        self.assertEqual(response.status_code,404)
        self.assertEqual(Note.objects.count(),1)
        note=Note.objects.get()
        self.assertEqual(note.title,self.note.title)
        self.assertEqual(note.text,self.note.text)
        self.assertEqual(note.slug,self.note.slug)
        self.assertEqual(note.author,self.author)
    def test_author_can_delete_note(self):
        self.assertEqual(Note.objects.count(),1)
        response=self.author_client.post(self.delete_url)
        self.assertEqual(Note.objects.count(),0)
        self.assertEqual(response.status_code,302)

    def test_not_author_cannot_delete_note(self):
        self.assertEqual(Note.objects.count(), 1)
        response = self.reader_client.post(self.delete_url)
        self.assertEqual(Note.objects.count(), 1)
        self.assertEqual(response.status_code, 404)