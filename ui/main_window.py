from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QTextEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QMessageBox,
)

from PySide6.QtCore import QTimer, Qt

from controllers.note_controller import NoteController

from controllers.note_controller import NoteController

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.current_note = None
        self.is_modified = False
        
        self.controller = NoteController()
        
        self.setWindowTitle("KnowledgePad")
        self.resize(1200, 750)

        self.timer = QTimer()
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.save_note)

        self.create_ui()
        self.load_notes()


    def create_ui(self):

        self.notes_list = QListWidget()
        self.notes_list.itemClicked.connect(self.open_note)

        self.search = QLineEdit()
        self.search.setPlaceholderText("🔍 Поиск заметок...")
        self.search.textChanged.connect(self.filter_notes)

        self.new_button = QPushButton("➕ Новая заметка")
        self.new_button.clicked.connect(self.new_note)

        self.delete_button = QPushButton("🗑 Удалить")
        self.delete_button.clicked.connect(self.delete_current_note)

        self.title = QLineEdit()
        self.title.setPlaceholderText("Название заметки")

        self.editor = QTextEdit()

        self.title.textChanged.connect(self.start_timer)
        self.editor.textChanged.connect(self.start_timer)

        left_layout = QVBoxLayout()
        left_layout.addWidget(self.search)
        left_layout.addWidget(self.new_button)
        left_layout.addWidget(self.delete_button)
        left_layout.addWidget(self.notes_list)

        right_layout = QVBoxLayout()
        right_layout.addWidget(self.title)
        right_layout.addWidget(self.editor)

        left_widget = QWidget()
        left_widget.setLayout(left_layout)

        right_widget = QWidget()
        right_widget.setLayout(right_layout)

        main_layout = QHBoxLayout()
        main_layout.addWidget(left_widget, 1)
        main_layout.addWidget(right_widget, 4)

        container = QWidget()
        container.setLayout(main_layout)

        self.setCentralWidget(container)

    def _fill_notes_list(self, notes):

        self.notes_list.clear()

        for note_id, title in notes:
            item = QListWidgetItem(title)
            item.setData(Qt.UserRole, note_id)
            self.notes_list.addItem(item)
    
    def start_timer(self):

        if self.current_note:
            self.is_modified = True
            self.timer.start(2000)


    def save_note(self):

        if not self.current_note:
            return

        if not self.is_modified:
            return

       
        
        self.controller.update_note(
        self.current_note,
        self.title.text(),
        self.editor.toPlainText()
)

        self.is_modified = False

    def load_notes(self):

        notes = self.controller.get_all_notes()

        self._fill_notes_list(notes)

        if notes and self.current_note is None:
            self.open_note(self.notes_list.item(0))



    def new_note(self):

        note_id = self.controller.create_note()

    

        self.current_note = note_id

        self.title.setText("Новая заметка")
        self.editor.clear()

        self.load_notes()


    def open_note(self, item):

        note_id = item.data(Qt.UserRole)

        self.current_note = note_id

        
        note = self.controller.get_note(note_id)

        if note:
        
            self.title.blockSignals(True)
            self.editor.blockSignals(True)
            
            self.title.setText(note.title)
            self.editor.setText(note.content)

           
            
           
            
            self.title.setText(note.title)
            self.editor.setText(note.content)

            self.title.blockSignals(False)
            self.editor.blockSignals(False)

            self.is_modified = False


    def filter_notes(self, text):

        
        notes = self.controller.search_notes(text)

        self._fill_notes_list(notes)


    def delete_current_note(self):

        if not self.current_note:
            return

        answer = QMessageBox.question(
            self,
            "Удаление заметки",
            "Удалить выбранную заметку?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:

            
            self.controller.delete_note(self.current_note)

            self.current_note = None
            self.title.clear()
            self.editor.clear()

            self.load_notes()
