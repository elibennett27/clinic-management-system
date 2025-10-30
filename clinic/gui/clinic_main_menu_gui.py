import sys

sys.path.append('../clinic')

from clinic.controller import Controller

from clinic.patient import Patient

from PyQt6.QtCore import Qt

from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QTableView 

from PyQt6.QtWidgets import QPushButton, QPlainTextEdit, QWidget, QLabel, QLineEdit, QMessageBox


from clinic.gui.patient_table_gui import PatientTableGUI

from clinic.gui.list_patient_gui import ListPatientGUI

from clinic.gui.clinic_patient_menu_gui import PatientMainMenu




class ClinicMainMenuGui(QMainWindow):

   def __init__(self, controller):

       super().__init__()

       self.controller = controller

       self.setWindowTitle("Medical Clinic Main Menu")

       

       self.current_patient = None

       self.setMinimumSize(300, 300)
       self.main_menu()

       self.back_button = QPushButton("Back")
       self.back_button.clicked.connect(self.go_back)


   def go_back(self):
       self.main_menu()


  

   def main_menu(self):
       self.back_button = QPushButton("Back")
       self.back_button.clicked.connect(self.go_back)


       self.main_window_label = QLabel("Main Menu")

       logout_button = QPushButton("Log Out")

       logout_button.clicked.connect(self.logout_button_clicked)

       search_button = QPushButton("Search")

       search_button.clicked.connect(self.search_button_clicked)

       

       create_button = QPushButton("Create")

       create_button.clicked.connect(self.create_button_clicked)

       

       retrieve_button = QPushButton("Retrieve Existing Patient")

       retrieve_button.clicked.connect(self.retrieve_button_clicked)

       

       update_button = QPushButton("Update Patient")

       update_button.clicked.connect(self.updated_button_clicked)

       

       delete_button = QPushButton("Delete Patient")

       delete_button.clicked.connect(self.delete_button_clicked)

       

       list_button = QPushButton("List Patients")

       list_button.clicked.connect(self.list_button_clicked)

       

       choose_button = QPushButton("Set Current Patient")

       choose_button.clicked.connect(self.choose_button_clicked)

       

       


       layout = QVBoxLayout()

       layout.addWidget(self.main_window_label)

       layout.addWidget(search_button)

       layout.addWidget(create_button)

       layout.addWidget(retrieve_button)

       layout.addWidget(update_button)

       layout.addWidget(delete_button)

       layout.addWidget(list_button)

       layout.addWidget(choose_button)

       layout.addWidget(logout_button)
      

       widget = QWidget()

       widget.setLayout(layout)

       self.setCentralWidget(widget)


   def logout_button_clicked(self):
       self.controller.logout()
       from clinic.gui.clinic_gui import ClinicGUI
       self.org_window = ClinicGUI()
       self.hide()
       self.org_window.show()



   def retrieve_button_clicked(self):

       retrieve_patient_layout = QVBoxLayout()

       

       self.inputed_name = QLineEdit()

       self.inputed_name.setPlaceholderText("Patient's Name:")

       

       retrieve_patient_layout.addWidget(self.inputed_name)

       

       retrieve_patient_widget = QWidget()

       retrieve_patient_widget.setLayout(retrieve_patient_layout)

       self.setCentralWidget(retrieve_patient_widget)

       

       actual_retrieve_button = QPushButton("Retrieve")

       actual_retrieve_button.clicked.connect(self.actually_retrieve)

       retrieve_patient_layout.addWidget(actual_retrieve_button)

       retrieve_patient_layout.addWidget(self.back_button)

       

   def list_button_clicked(self):

       

       list_patient_layout = QVBoxLayout()

       list_patient_widget = QWidget()

       list_patient_widget.setLayout(list_patient_layout)

       self.setCentralWidget(list_patient_widget)
      

       self.actually_list()

       

   

   def create_button_clicked(self):

       create_patient_layout = QVBoxLayout()

      

       

       self.inputed_phn = QLineEdit()

       self.inputed_phn.setPlaceholderText("Patient's PHN:")

    

       create_patient_layout.addWidget(self.inputed_phn)


       self.inputed_name = QLineEdit()

       self.inputed_name.setPlaceholderText("Patient's Name:")


       create_patient_layout.addWidget(self.inputed_name)


       self.inputed_birth_date = QLineEdit()

       self.inputed_birth_date.setPlaceholderText("Patient's birthdate:")

       

       create_patient_layout.addWidget(self.inputed_birth_date)

       

       self.inputed_phone = QLineEdit()

       self.inputed_phone.setPlaceholderText("Patient's phone:")

       

       create_patient_layout.addWidget(self.inputed_phone)

       

       self.inputed_email = QLineEdit()

       self.inputed_email.setPlaceholderText("Patiet's email:")

       

       create_patient_layout.addWidget(self.inputed_email)

       

       self.inputed_address = QLineEdit()

       self.inputed_address.setPlaceholderText("Patient's address")

       

       create_patient_layout.addWidget(self.inputed_address)




       create_patient_widget = QWidget()

       create_patient_widget.setLayout(create_patient_layout)

       self.setCentralWidget(create_patient_widget)

       actual_create_button = QPushButton("Create Patient")

       actual_create_button.clicked.connect(self.actually_create)

       create_patient_layout.addWidget(actual_create_button)

       create_patient_layout.addWidget(self.back_button)


       # Continue here with your code!

       

   def delete_button_clicked(self):

       delete_layout = QVBoxLayout()

      

       

       self.inputed_phn = QLineEdit()

       self.inputed_phn.setPlaceholderText("Patient's PHN:")

    

       delete_layout.addWidget(self.inputed_phn)

       

       delete_widget = QWidget()

       delete_widget.setLayout(delete_layout)

       self.setCentralWidget(delete_widget)


       

       actual_delete_button = QPushButton("Delete Patient")

       actual_delete_button.clicked.connect(self.actually_delete)

       delete_layout.addWidget(actual_delete_button)

       delete_layout.addWidget(self.back_button)


   def search_button_clicked(self):

       search_layout = QVBoxLayout()

      

       

       self.inputed_phn = QLineEdit()

       self.inputed_phn.setPlaceholderText("Patient's PHN:")

    

       search_layout.addWidget(self.inputed_phn)

       

       search_widget = QWidget()

       search_widget.setLayout(search_layout)

       self.setCentralWidget(search_widget)


       

       actual_search_button = QPushButton("Search")

       actual_search_button.clicked.connect(self.actually_search)

       search_layout.addWidget(actual_search_button)

       search_layout.addWidget(self.back_button)

       

   def updated_button_clicked(self):

       updated_layout = QVBoxLayout()

      

       

       self.inputed_key = QLineEdit()

       self.inputed_key.setPlaceholderText("Enter PHN of Patient to update")

       

       updated_layout.addWidget(self.inputed_key)

       

       self.inputed_phn = QLineEdit()

       self.inputed_phn.setPlaceholderText("New PHN")

    

       updated_layout.addWidget(self.inputed_phn)

       

       self.inputed_name = QLineEdit()

       self.inputed_name.setPlaceholderText("New Name:")


       updated_layout.addWidget(self.inputed_name)


       self.inputed_birth_date = QLineEdit()

       self.inputed_birth_date.setPlaceholderText("New birthdate:")

       

       updated_layout.addWidget(self.inputed_birth_date)

       

       self.inputed_phone = QLineEdit()

       self.inputed_phone.setPlaceholderText("New phone:")

       

       updated_layout.addWidget(self.inputed_phone)

       

       self.inputed_email = QLineEdit()

       self.inputed_email.setPlaceholderText("New email:")

       

       updated_layout.addWidget(self.inputed_email)

       

       self.inputed_address = QLineEdit()

       self.inputed_address.setPlaceholderText("New address")

       

       updated_layout.addWidget(self.inputed_address)


       

       

       

       update_widget = QWidget()

       update_widget.setLayout(updated_layout)

       self.setCentralWidget(update_widget)


       

       actual_update_button = QPushButton("Update Patient")

       actual_update_button.clicked.connect(self.actually_update)

       updated_layout.addWidget(actual_update_button)

       updated_layout.addWidget(self.back_button)

       

       

#    def current_button_clicked(self):

#        current_layout = QVBoxLayout()

      

       

#        self.inputed_phn = QLineEdit()

#        self.inputed_phn.setPlaceholderText("Patient's PHN:")

    

#        current_layout.addWidget(self.inputed_phn)

       

#        current_widget = QWidget()

#        current_widget.setLayout(current_layout)

#        self.setCentralWidget(current_widget)


       

#        actual_current_button = QPushButton("Set Current Patient")

#        actual_current_button.clicked.connect(self.actually_current)

#        current_layout.addWidget(actual_current_button)

       

#    def actually_current(self):

#        phn = int(self.inputed_phn.text().strip())

#        current_patient = self.controller.set_current_patient(phn)

#        if current_patient:

#            #MessageBox.information(self, "Retrieve Patient", f"Retrieving patient:")

#            self.hide()

#            self.fifthWindow = CurrentPatientGUI(self.controller, phn)

#            self.fifthWindow.show()

#        else:

#            QMessageBox.warning(self, "Input Error", "Please enter a valid PHN.")


       

   def actually_update(self):
       key = -1
       try:
           key = int(self.inputed_phn.text().strip())
       except ValueError:  # Use ValueError for invalid conversions to int
           self.show_error("Invalid phn")


      # key = int(self.inputed_key.text().strip())
       new_phn = -1
       try:
           new_phn = int(self.inputed_phn.text().strip())
       
       except ValueError:
           self.show_error("Invalid phn")

       if (key == -1 or new_phn == -1):
           self.show_error("Invalid phn")
       name = self.inputed_name.text().strip()

       birth_date = self.inputed_birth_date.text().strip()

       phone = self.inputed_phone.text().strip()

       email = self.inputed_email.text().strip()

       address = self.inputed_address.text().strip()

       

       try:

           #new_patient = Patient(new_phn, name, birth_date, phone, email, address)

           updated_patient = self.controller.update_patient(key, new_phn, name, birth_date, phone, email, address)

           if updated_patient:

               self.show_confirmation("patient successfully updated!")

           else:

               self.show_error("Failed to update patient.")

       except ValueError as e:

           self.show_error(str(e))

       except Exception as e:

           self.show_error("An error occurred: " + str(e))

       

       


   

   def actually_retrieve(self):

       name = self.inputed_name.text()

       patient_to_retrieve = self.controller.retrieve_patients(name)

       if patient_to_retrieve:

           #MessageBox.information(self, "Retrieve Patient", f"Retrieving patient:")

           #self.hide()

           self.thirdWindow = PatientTableGUI(self.controller, name)

           self.thirdWindow.show()

           

       else:

           QMessageBox.warning(self, "Input Error", "Please enter a patient's name.")


   def actually_search(self):
       phn = -1
       try:
           phn = int(self.inputed_phn.text().strip())
       except ValueError:  # Use ValueError for invalid conversions to int
           self.show_error("Invalid phn")

    
       

       if (self.controller.search_patient(phn)):

           patient = self.controller.search_patient(int(self.inputed_phn.text().strip()))


           patient_info_layout = QVBoxLayout()

           patient_info_widget = QWidget()

           patient_info_widget.setLayout(patient_info_layout)

           self.setCentralWidget(patient_info_widget)

           self.phn_Label = QLabel(str(patient.phn))

           self.nameLabel = QLabel(patient.name)

           patient_info_layout.addWidget(self.phn_Label)

           patient_info_layout.addWidget(self.nameLabel)
           
           patient_info_layout.addWidget(self.back_button)


       else:
           self.show_error("No patient with that phn")

        

           

   def actually_create(self):
       phn = -1
       try:
           phn = int(self.inputed_phn.text().strip())
       except ValueError:  # Use ValueError for invalid conversions to int
           self.show_error("Invalid phn")

       if (phn == -1):
           self.show_error("Invalid phn")
       else:
           

           name = self.inputed_name.text().strip()

           birth_date = self.inputed_birth_date.text().strip()

           phone = self.inputed_phone.text().strip()

           email = self.inputed_email.text().strip()

           address = self.inputed_address.text().strip()

       

          

                #new_patient = Patient(phn, name, birth_date, phone, email, address)

           create_patient = self.controller.create_patient(phn, name, birth_date, phone, email, address)

           if create_patient:

               self.show_confirmation("patient successfully created!")

           else:

               self.show_error("Failed to create patient.")

        #    except ValueError as e:
           

            

        #           self.show_error(str(e))

        #    except Exception as e:

        #        self.show_error("An error occurred: " + str(e))

           
       

       
           

   def actually_delete(self):
       phn = -1
       try:
           phn = int(self.inputed_phn.text().strip())
       except ValueError:  # Use ValueError for invalid conversions to int
           self.show_error("Invalid phn")


       

       try:

           #new_patient = Patient(new_phn, name, birth_date, phone, email, address)

           delete_patient = self.controller.delete_patient(phn)

           if delete_patient:

               self.show_confirmation("patient successfully deleted!")

           else:

               self.show_error("Failed to delete patient.")

       except ValueError as e:

           self.show_error(str(e))

       except Exception as e:

           self.show_error("An error occurred: " + str(e))

   

   def actually_list(self):

       patient_list = self.controller.list_patients()

       if patient_list:

           #MessageBox.information(self, "Retrieve Patient", f"Retrieving patient:")

           

           self.fourthWindow = ListPatientGUI(self.controller)

           self.fourthWindow.show()

           self.main_menu()

           

       else:

           QMessageBox.warning(self, "Input Error", "Please enter a patient's name.")

    
        
   def choose_button_clicked(self):

        choose_layout = QVBoxLayout()
       
        
        self.inputed_phn = QLineEdit()
        self.inputed_phn.setPlaceholderText("Patient's PHN:")
     
        choose_layout.addWidget(self.inputed_phn)
        
        choose_widget = QWidget()
        choose_widget.setLayout(choose_layout)
        self.setCentralWidget(choose_widget)

        
        actual_choose_button = QPushButton("Choose")
        actual_choose_button.clicked.connect(self.actually_choose)
        choose_layout.addWidget(actual_choose_button)
        choose_layout.addWidget(self.back_button)

   def actually_choose(self):
       current_patient_phn = -1
       try:
          current_patient_phn = int(self.inputed_phn.text().strip())
       except ValueError:  # Use ValueError for invalid conversions to int
           self.show_error("Invalid phn")

      # current_patient_phn = int(self.inputed_phn.text().strip())
       if (self.controller.search_patient(current_patient_phn)):
           
            if (self.controller.set_current_patient(current_patient_phn)):
              
               current_patient = self.controller.set_current_patient(current_patient_phn)
               self.current_patient = current_patient
               self.hide()
               self.secondWindow = PatientMainMenu(self.controller, current_patient)
               self.secondWindow.show()
            else:
                self.show_error("Couldn't set patient")

       else:
         self.show_error("Couldn't find patient")


           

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





        



        
    