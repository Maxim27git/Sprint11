from django.contrib.auth import get_user_model
from .common import NotesTestCase
from notes.forms import NoteForm
User=get_user_model()
class TestContent(NotesTestCase):
    def test_have_for(self):
        test_cases=[
            (self.author_client,True),
            (self.reader_client,False),
        ]
        for client, expected_is_note in test_cases:
            with self.subTest(client=client,expected_is_note=expected_is_note):
                response=client.get(self.list_url)
                self.assertIn('object_list',response.context)
                object_list=response.context['object_list']
                self.assertEqual(self.note in object_list,expected_is_note)
    def test_add_edit_has_initial_data(self):
         test_cases=[self.edit_url,self.add_url]
         for url in test_cases:
            with self.subTest(url=url):
                response=self.author_client.get(url)
                self.assertIn('form',response.context)
                form=response.context['form']
                self.assertIsInstance(form,NoteForm)
