import sys
sys.path.append('../..')  
from clinic.controller import Controller

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout
from PyQt6.QtWidgets import QPushButton, QPlainTextEdit, QWidget, QLabel, QLineEdit

from clinic.gui.clinic_main_menu_gui import ClinicMainMenuGui

class ClinicGUI(QMainWindow):

    def __init__(self):
        super().__init__()
   
        self.controller = Controller(True)
        self.main_menu()
     

    def main_menu(self):
        self.setWindowTitle("Clinic")
      
        self.setMinimumSize(300, 300)

        self.main_window_label = QLabel("Medical Clinic")

        login_button = QPushButton("Login")
        login_button.clicked.connect(self.login_button_clicked)
        quit_button = QPushButton("Quit")
        quit_button.clicked.connect(self.quit_button_clicked)

        layout = QVBoxLayout()
        layout.addWidget(self.main_window_label)
        layout.addWidget(login_button)
        layout.addWidget(quit_button)
        
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)
        


        # Continue here with your code!

    def login_button_clicked(self):
        layout = QVBoxLayout()
       
        
        self.inputed_username = QLineEdit()
        self.inputed_password = QLineEdit()
        self.inputed_username.setPlaceholderText("Username:")
        self.inputed_password.setPlaceholderText("Password:")
        layout.addWidget(self.inputed_username)
        layout.addWidget(self.inputed_password)
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

        
        actual_login_button = QPushButton("Login")
        actual_login_button.clicked.connect(self.actually_login)
        layout.addWidget(actual_login_button)
        
        cancel_button = QPushButton("Cancel")
        cancel_button.clicked.connect(self.cancel_button_clicked)

   
   
        layout.addWidget(cancel_button)


    def actually_login(self):
        
        if (self.controller.login(self.inputed_username.text(), self.inputed_password.text())):
            
            
            self.hide()
            self.secondWindow = ClinicMainMenuGui(self.controller)
            self.secondWindow.show()


        
        else:
            self.login_buton_clicked()
 
    def cancel_button_clicked(self):
        self.main_menu()



    def quit_button_clicked(self):
        self.close()
    



def main():
    app = QApplication(sys.argv)
    window = ClinicGUI()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()
