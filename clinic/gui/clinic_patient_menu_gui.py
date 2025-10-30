import sys
sys.path.append('../clinic')
from clinic.controller import Controller
from clinic.patient import Patient
from clinic.note import Note

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout
from PyQt6.QtWidgets import QPushButton, QPlainTextEdit, QWidget, QLabel, QLineEdit


class PatientMainMenu(QMainWindow):

    def __init__(self, controller, patient):
        super().__init__()
        self.controller = controller
        self.patient = patient
        self.main_menu()
        

    def go_back(self):
        self.main_menu()


    def main_menu(self):
        
        self.back_button = QPushButton("Back")
        self.back_button.clicked.connect(self.go_back)

        self.setWindowTitle("Patient Menu")
        self.setMinimumSize(600,600)

        self.main_window_label = QLabel("Patient Menu")
   
        update_note_button = QPushButton("Update Note")
        update_note_button.setFixedHeight(70)
        update_note_button.clicked.connect(self.update_note_clicked)
        
        create_note_button = QPushButton("Create Note")
        create_note_button.setFixedHeight(70)
        create_note_button.clicked.connect(self.create_note_clicked)

        delete_note_button = QPushButton("Delete Note")
        delete_note_button.setFixedHeight(70)
        delete_note_button.clicked.connect(self.delete_note_clicked)

        retrieve_notes_button = QPushButton("Retrieve Notes")
        retrieve_notes_button.setFixedHeight(70)
        retrieve_notes_button.clicked.connect(self.retrieve_notes_clicked)

        list_notes_button = QPushButton("List Notes")
        list_notes_button.setFixedHeight(70)
        list_notes_button.clicked.connect(self.list_notes_clicked)

        unset_patient_button = QPushButton("Unset Patient")
        unset_patient_button.setFixedHeight(70)
        unset_patient_button.clicked.connect(self.unset_patient_clicked)

        layout = QVBoxLayout()
        layout.addWidget(self.main_window_label)
        layout.addWidget(update_note_button)
        layout.addWidget(create_note_button)
        layout.addWidget(delete_note_button)
        layout.addWidget(retrieve_notes_button)
        layout.addWidget(list_notes_button)
        layout.addWidget(unset_patient_button)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

    

       
    def unset_patient_clicked(self):

        self.controller.unset_current_patient()
        from clinic.gui.clinic_main_menu_gui import ClinicMainMenuGui

        self.new_window = ClinicMainMenuGui(self.controller)

        self.hide()


        self.new_window.show()
        self.new_window.main_menu()

    def update_note_clicked(self):
        
        layout = QVBoxLayout()
        self.input_code = QLineEdit()
        self.input_code.setPlaceholderText("Note's code: ")
        layout.addWidget(self.input_code)

        
        self.update_note_button = QPushButton("Update")
        self.update_note_button.clicked.connect(self.actually_update_note)

        layout.addWidget(self.update_note_button)

        layout.addWidget(self.back_button)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

        


    def actually_update_note(self):
        code = -1
        try:
            code = int(self.input_code.text())
        except ValueError:
            self.show_error("Invalid phn")
        
        if (code == -1):
            self.show_error("Invalid phn")

        else:


            if not self.controller.search_note(int(self.input_code.text())):
                self.show_error("No note was found")

            update_layout = QVBoxLayout()
     
            self.old_note = self.controller.search_note(int(self.input_code.text()))
        
        
            self.old_note_str = str(self.old_note)

            self.old_note_str = QLabel(self.old_note_str)

            update_layout.addWidget(self.old_note_str)

            self.new_note_text = QLineEdit()
            self.new_note_text.setPlaceholderText("Type updated note here: ")

            self.actual_update_button = QPushButton("Update")
            self.actual_update_button.clicked.connect(self.actual_update_clicked)
       
            update_layout.addWidget(self.actual_update_button)

            update_layout.addWidget(self.new_note_text)
            update_layout.addWidget(self.back_button)

            widget = QWidget()
            widget.setLayout(update_layout)
            self.setCentralWidget(widget)

    def actual_update_clicked(self):
        
        

        if self.controller.update_note(self.old_note.code, self.new_note_text.text()):
                
            self.show_confirmation("Note successfully updated")

        
        else:

            self.show_error("Note was not updated")


    def delete_note_clicked(self):
        layout = QVBoxLayout()
        self.input_code= QLineEdit()
        self.input_code.setPlaceholderText("Note's code: ")
        layout.addWidget(self.input_code)

        self.delete_note_button = QPushButton("Delete")
        self.delete_note_button.clicked.connect(self.actually_delete)
        layout.addWidget(self.delete_note_button)
        layout.addWidget(self.back_button)
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

    
    def actually_delete(self):
        input_code = -1
        try:
            input_code = int(self.input_code.text())
        except ValueError:
            self.show_error("Invalid phn")
        
        if (input_code == -1):
            self.show_error("Invalid phn")
        
        else:

            if (self.controller.delete_note(input_code)):
                self.show_confirmation("Note successfully deleted")

            else:
                self.show_error("Note could not be deleted")
    
    def create_note_clicked(self):
        layout = QVBoxLayout()
        self.input_note = QLineEdit()
        self.input_note.setPlaceholderText("Write your note here: ")

        
        layout.addWidget(self.input_note)
        self.actual_create = QPushButton("Create")
        self.actual_create.clicked.connect(self.actually_create_note)
        layout.addWidget(self.actual_create)
        layout.addWidget(self.back_button)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)


    def actually_create_note(self):
        if (self.controller.create_note(self.input_note.text())):
            self.show_confirmation("Note successfully created")

        else:
            self.show_error("Note could not be created")


    def retrieve_notes_clicked(self):
        layout = QVBoxLayout()
        self.retrieve_keyword = QLineEdit()
        self.retrieve_keyword.setPlaceholderText("Keyword: ")
        layout.addWidget(self.retrieve_keyword)

        self.retrieve_notes_button = QPushButton("Retrieve")
        self.retrieve_notes_button.clicked.connect(self.actually_retrieve)
        layout.addWidget(self.retrieve_notes_button)
        layout.addWidget(self.back_button)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

    def actually_retrieve(self):
        if (self.controller.retrieve_notes(self.retrieve_keyword.text())):
            
            layout = QVBoxLayout()
            self.notes_plain_text = QPlainTextEdit()

            list_of_notes = self.controller.retrieve_notes(self.retrieve_keyword.text())

            for note in list_of_notes:
                self.notes_plain_text.appendPlainText(str(note))

            layout.addWidget(self.notes_plain_text)

            
            
            layout.addWidget(self.back_button)

            widget = QWidget()
            widget.setLayout(layout)
            self.setCentralWidget(widget)
            
        else:
            self.show_error(f"Could not retrieve any notes with keyword: {self.retrieve_keyword.text()}")



    def list_notes_clicked(self):

        layout = QVBoxLayout()
        self.notes_plain_text = QPlainTextEdit()

        list_of_notes = self.controller.list_notes()

        for note in list_of_notes:
            self.notes_plain_text.appendPlainText(str(note))

        layout.addWidget(self.notes_plain_text)
        layout.addWidget(self.back_button)
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

    

    def show_confirmation(self, message):

        confirmation_layout = QVBoxLayout()

        confirmation_widget = QWidget()

        confirmation_widget.setLayout(confirmation_layout)

        self.setCentralWidget(confirmation_widget)

        confirmation_label = QLabel(message)

        confirmation_layout.addWidget(confirmation_label)

        confirmation_layout.addWidget(self.back_button)


    def show_error(self, message):

        error_layout = QVBoxLayout()

        error_widget = QWidget()

        error_widget.setLayout(error_layout)

        self.setCentralWidget(error_widget)

        error_label = QLabel(message)

        error_layout.addWidget(error_label)

        error_layout.addWidget(self.back_button)

  
        
