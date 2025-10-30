import sys


from PyQt6.QtCore import Qt

from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout

from PyQt6.QtWidgets import QPushButton, QTableView, QWidget


from clinic.controller import Controller

from clinic.patient import Patient

from clinic.gui.patient_table_model import PatientTableModel

#from clinic.gui.clinic_main_menu_gui import ClinicMainMenuGui

#from list_product_gui import ListProductGUI


class PatientTableGUI(QMainWindow):


   def __init__(self, controller, name):

       super().__init__()

       self.controller = controller

       self.setWindowTitle("Patients")

       self.resize(600, 400)

       self.name = name


       # add sub windows

       #self.add_product_gui = AddProductGUI(self.controller, parent=self)

       #self.list_product_gui = ListProductGUI(self.controller)


       self.patient_table = QTableView()


       self.patient_model = PatientTableModel(self.controller, self.name)

       self.patient_table.setModel(self.patient_model)


       #add_button = QPushButton("Add Product")

       #add_button.clicked.connect(self.add_button_clicked)

   

       # connect the double click signal to allow storing the current product's code

       self.current_patient_code = None

       self.patient_table.doubleClicked.connect(self.list_patient_requested)


       layout = QVBoxLayout()

       layout.addWidget(self.patient_table)

       #layout.addWidget(add_button)


       widget = QWidget()

       widget.setLayout(layout)

       self.setCentralWidget(widget)

       self.refresh_table(self.name)


   def refresh_table(self, name):

       # TODO: Bring the code from the refresh_button_clicked() from the

       # previous exercise, and add it here.

       self.patient_model.refresh_data(name)

       self.patient_table.setColumnWidth(1, 250)





   #def add_button_clicked(self):

       # TODO: After you fix the AddProductGUI class,add code here to

       # show that secondary window.

       #self.add_product_gui.show()



   def list_patient_requested(self):

       ''' store the current product's code when the user selects a row '''

       index = self.patient_table.selectionModel().currentIndex()

       self.current_product_code = int(index.sibling(index.row(), 0).data())

       # Notice that the selected product's code is passed to the new

       # window's list_product() method, which is needed to search the

       # correct product, and list it in the new window.

       self.list_patient_gui.list_product(self.current_product_code)

       self.list_patient_gui.show()


   def closeEvent(self, event):

       ''' close all the secondary windows when this window is closed '''

       for window in QApplication.topLevelWidgets():

           window.close()


def main():

   app = QApplication(sys.argv)

   window = PatientTableGUI()

   window.show()

   app.exec()



if __name__ == '__main__':

   main()