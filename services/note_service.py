from database.note_repository import NoteRepository


class NoteService:

    def __init__(self):
        self.repository = NoteRepository()


    def create_note(self, title="Новая заметка", content=""):

        if not title.strip():
            title = "Новая заметка"

        return self.repository.add_note(
            title,
            content
        )


    def get_notes(self):

        return self.repository.get_notes()


    def get_note(self, note_id):

        return self.repository.get_note(note_id)


    def update_note(self, note_id, title, content):

        if not title.strip():
            title = "Без названия"

        self.repository.update_note(
            note_id,
            title,
            content
        )


    def delete_note(self, note_id):

        self.repository.delete_note(note_id)


    def search_notes(self, text):

        return self.repository.search_notes(text)