
from services.note_service import NoteService



        
class NoteController:

    def __init__(self):
        self.service = NoteService()        


    
    def create_note(self, title="Новая заметка", content=""):
        
        
        return self.service.create_note(
            title,
            content
        )


    def get_all_notes(self):
        
        return self.service.get_notes()


    def get_note(self, note_id):
        
        return self.service.get_note(note_id)


    def update_note(self, note_id, title, content):

        
        self.service.update_note(
            note_id,
            title,
            content
        )


    def delete_note(self, note_id):

    
        self.service.delete_note(
            note_id
        )


    def search_notes(self, text):

        
        return self.service.search_notes(
        
            text
        )