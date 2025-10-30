import sys

from PyQt6.QtCore import Qt, QAbstractTableModel


from clinic.controller import Controller

from clinic.patient import Patient



class PatientTableModel(QAbstractTableModel):

   def __init__(self, controller, name):

       super().__init__()

       self.controller = controller

       self._data = []

       self.name = name

       self.refresh_data(self.name)

   


   def refresh_data(self, name):

       self._data = []

       # TODO: Bring your full refresh_data() code from the previous exercise.

       patient_list = self.controller.retrieve_patients(name)