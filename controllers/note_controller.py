from database.db import (
    add_note,
    get_notes,
    get_note,
    update_note,
    delete_note,
    search_notes,
)


class NoteController:


    def create_note(self, title="Новая заметка", content=""):
        return add_note(title, content)


    def get_all_notes(self):
        return get_notes()


    def get_note(self, note_id):
        return get_note(note_id)


    def update_note(self, note_id, title, content):
        update_note(
            note_id,
            title,
            content
        )


    def delete_note(self, note_id):
        delete_note(note_id)


    def search_notes(self, text):
        return search_notes(text)