from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QTextEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit
)

from PySide6.QtCore import QTimer

from database.db import (
    add_note,
    get_notes,
    get_note,
    update_note,
    search_notes
)


class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.current_note = None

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


        self.new_button = QPushButton("➕ Новая заметка")
        self.new_button.clicked.connect(self.new_note)
        
        self.search = QLineEdit()
        self.search.setPlaceholderText("🔍 Поиск заметок...")
        self.search.textChanged.connect(self.filter_notes)

        self.search = QLineEdit()
        self.search.setPlaceholderText("🔍 Поиск...")
        self.search.textChanged.connect(self.filter_notes)

        self.title = QLineEdit()
        self.title.setPlaceholderText("Название заметки")


        self.editor = QTextEdit()


        self.title.textChanged.connect(self.start_timer)
        self.editor.textChanged.connect(self.start_timer)


        left = QVBoxLayout()
        left.addWidget(self.search)
        left.addWidget(self.new_button)
        left.addWidget(self.notes_list)
        


        right = QVBoxLayout()
        right.addWidget(self.title)
        right.addWidget(self.editor)


        left_widget = QWidget()
        left_widget.setLayout(left)


        right_widget = QWidget()
        right_widget.setLayout(right)


        main = QHBoxLayout()

        main.addWidget(left_widget,1)
        main.addWidget(right_widget,4)


        container = QWidget()
        container.setLayout(main)

        self.setCentralWidget(container)


    def start_timer(self):

        if self.current_note:
            self.timer.start(2000)


    def save_note(self):

        if self.current_note:

            update_note(
                self.current_note,
                self.title.text(),
                self.editor.toPlainText()
            )

            self.load_notes()


    def load_notes(self):

        self.notes_list.clear()

        for note_id, title in get_notes():

            self.notes_list.addItem(
                f"{note_id}: {title}"
            )


    def new_note(self):

        note_id = add_note()

        self.current_note = note_id

        self.title.setText("Новая заметка")
        self.editor.clear()

        self.load_notes()


    def open_note(self,item):

        note_id = int(
            item.text().split(":")[0]
        )

        self.current_note = note_id

        note = get_note(note_id)

        if note:

            self.title.setText(note[0])
            self.editor.setText(note[1])

            self.title.setText(note[0])
            self.editor.setText(note[1])

    def filter_notes(self, text):

            self.notes_list.clear()

            notes = search_notes(text)

            for note_id, title in notes:
                self.notes_list.addItem(
                    f"{note_id}: {title}"
                )
