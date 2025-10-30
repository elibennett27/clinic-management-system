from clinic.patient import Patient
from clinic.dao.patient_encoder import PatientEncoder
from clinic.dao.patient_decoder import PatientDecoder
from clinic.exception.illegal_operation_exception import IllegalOperationException
import json


# this is the initializer method for the PatientDAOJSON class that will initialize all the fields needed to operate on the collection of patients and if autosave is on will load patients into the collection of patients from the json file

class PatientDAOJSON:

   def __init__(self, autosave):

       self.patient_collection = []

       self.autosave = autosave

       self.filename = 'clinic/patients.json'

       if self.autosave:

           self.load_patients()

# this is the load patients method that will take the dictionary of patients from json and use the patient decoder to correctly load said patients into the patient collection that we will operate with in this class
   def load_patients(self):
       try:

           with open(self.filename, 'r') as file:

               self.patient_collection = json.load(file, cls=PatientDecoder)

       except (FileNotFoundError, json.JSONDecodeError):

           self.patient_collection = [] 

   
# this is the save patients method that will dummp the current state of the patient collection itno the json file with help from the patient encoder
   def save_patients(self):

       if self.autosave:

           with open(self.filename, 'w') as file:

               json.dump(self.patient_collection, file, cls=PatientEncoder)

       
# searches for a patient in the list and returns a patient if they found a patient with passed key
   def search_patient(self, key):

       for patient in self.patient_collection:

           if patient.phn == key:

              return patient

       return None


# appends a patient to the patient collection and if autosave is on saves new patient collection to json file
   def create_patient(self, patient):

       if self.search_patient(patient.phn):

           raise IllegalOperationException("cannot add a patient with a phn that is already registered")

       

       self.patient_collection.append(patient)

       if self.autosave:

           self.save_patients()

           

       return patient



# updates specific patient from  patient collection and if autosave is on saves new patient collection to json file
   def update_patient(self, key, patient):

       patient_to_update = self.search_patient(key)

       patient_to_update.set_patient(patient)

       if self.autosave:

           self.save_patients()

       return True

# looks for key words like the patient's first name or last name and if we find a correct match we append them to a list

   def retrieve_patients(self, search_string):

      ''' retrieves patients by text '''


      retrieved_patients = []

      for patient in self.patient_collection:

         if search_string in patient.name:

           retrieved_patients.append(patient)

      return retrieved_patients


# deletes patien with key from patient collection and if autosave is on saves updated patient collection to json file
   def delete_patient(self, key):


       patient_to_delete = self.search_patient(key)

       if not patient_to_delete:

           raise IllegalOperationException("cannot delete patient with a phn that is not registered")


       self.patient_collection.remove(patient_to_delete)

       if self.autosave:

           self.save_patients()

       return True


# appends all patients from patients collection to a new list and returns said list
   def list_patients(self):


       patient_list = []

       for patient in self.patient_collection:

           patient_list.append(patient)


       return patient_list

   
