from clinic.patient import Patient
from clinic.note import Note
from clinic.dao.patient_dao_json import PatientDAOJSON
import time
import hashlib
from clinic.exception.invalid_login_exception import InvalidLoginException
from clinic.exception.duplicate_login_exception import DuplicateLoginException
from clinic.exception.invalid_logout_exception import InvalidLogoutException
from clinic.exception.illegal_access_exception import IllegalAccessException
from clinic.exception.illegal_operation_exception import IllegalOperationException
from clinic.exception.no_current_patient_exception import NoCurrentPatientException


class Controller:

    # initializes controller with all fields needed to operate controller's methods
    # opens users' txt file and stores usernames and passwords in users dictionary

   def __init__(self, autosave):

       self.logged_in = False

       self.current_patient = None

       self.set = False

       self.autosave = autosave

       self.patient_dao_json = PatientDAOJSON(self.autosave)

       

       self.users = {}

       with open('users.txt', 'r') as file:

           for line in file:

               username, password_hash = line.strip().split(',')

               self.users[username] = password_hash



# converts the password to bytes, uses hashing algorithm sha256 and gets the hexadecimal digest of the hashed password
   def get_password_hash(self, password):

   

       encoded_password = password.encode('utf-8')     

       hash_object = hashlib.sha256(encoded_password)    

       hex_dig = hash_object.hexdigest()       

       return hex_dig


   # checks if a user has the appropriate username and password to login, using the get_password_hash function to be able to check if encoded password matches

   def login(self, username, password):

       if self.logged_in:

           raise DuplicateLoginException("cannot login again while still logged in")


       if self.users.get(username):

           password_hash = self.get_password_hash(password)

           if self.users.get(username) == password_hash:

               self.logged_in = True

               return True

       raise InvalidLoginException("Invalid username or password")


   # returns a boolean on whether the account is logged in [TRUE] or logged out [FALSE]

   def is_logged(self):

       return self.logged_in


   # if account is logged_in we set logged_in to false so the account is logged out and can no longer access the other functions

   def logout(self):

       if not self.logged_in:

           raise InvalidLogoutException("log out only after being logged in")


       elif self.logged_in:

           self.logged_in = False

           return True

       return False


   # if person is logged in we'll create a new patient and pass it as an argument in our patient_dao_json create_patient function

   def create_patient(self, phn, name, birth_date, phone, email, address):

     

      if not self.logged_in:

          raise IllegalAccessException("must be logged in first")
         

      new_patient = Patient(phn, name, birth_date, phone, email, address)

      return self.patient_dao_json.create_patient(new_patient)




   # if person is logged in we delegate the rest to patient_dao_json 

   def search_patient(self, phn):

       if not self.logged_in:

           raise IllegalAccessException("cannot search patient without logging in")

       return self.patient_dao_json.search_patient(phn)


   # this function checks if a patient with a given phn actually exists in the list and returns a boolean

   def is_patient_in(self, phn):

       if not self.logged_in:

           raise IllegalAccessException("cannot search patient without logging in")

       for patient in self.patient_dao_json.patient_collection:

           if phn == patient.phn:

               return True

       return False


   # if patient is logged in we search through the patient list we pass name as an argument to our patient_dao_json function retrieve_patients
  

   def retrieve_patients(self, name):

       if not self.logged_in:

           

           raise IllegalAccessException("cannot retrieve patients without logging in")


       return self.patient_dao_json.retrieve_patients(name)


# if person is logged in, there is a patient with the original phn, no current patient is set and there is no patient in the list with the new phn 
# we pass on the original phn and the new patient info to our update_patient method in patient_dao_json 


   def update_patient(self, org_phn, new_phn, new_name, birth_date, new_phone, new_email, new_address):


       if not self.logged_in:

           raise IllegalAccessException("cannot update patient without logging in")


       patient_to_update = self.search_patient(org_phn)

       if not patient_to_update:

           raise IllegalOperationException("cannot update patient with a phn that is not registered")

       if self.set:

           raise IllegalOperationException("cannot update the current patient")

       if org_phn != new_phn and self.search_patient(new_phn):

           raise IllegalOperationException("cannot update patient and give them a registered phn")


       new_patient_info = Patient(new_phn, new_name, birth_date, new_phone, new_email, new_address)

       return self.patient_dao_json.update_patient(org_phn, new_patient_info)

       
   # if a person is logged in and a patient with the given phn exists then we delete that patient from the list in patient_dao_json

   def delete_patient(self, phn):

       if not self.logged_in:

           raise IllegalAccessException("cannot delete patient without logging in")

       if self.set:

           raise IllegalOperationException("cannot delete the current patient")


       return self.patient_dao_json.delete_patient(phn)

           
   # if logged in we return the list of patients from patient_dao_json 

   def list_patients(self):

       if not self.logged_in:

           raise IllegalAccessException("cannot list patients without logging in")

       return self.patient_dao_json.list_patients()


   # if logged in we set the desired current patient to the patient with the phn given

   def set_current_patient(self, phn):

       if not self.logged_in:

           raise IllegalAccessException("cannot set patient without logging in")


       self.current_patient = self.search_patient(phn)

       if not self.current_patient:

           raise IllegalOperationException("cannot set non-existent patient as the current patient")

       self.set = True

       return self.current_patient


   # if there is a current patient we unset it by setting it to None and False

   def unset_current_patient(self):

       if not self.logged_in:

           raise IllegalAccessException("cannot unset patient without logging in")

       if self.set:

           self.current_patient = None

           self.set = False


   # if logged in we return the current patient       

   def get_current_patient(self):

       if not self.logged_in:

           raise IllegalAccessException("cannot get patient without logging in")

       return self.current_patient


   # checks if user is logged in and if a current patient is set, rest is in note_dao_pickle

   def create_note(self, text):

       if not self.logged_in:

           raise IllegalAccessException("cannot create note without logging in")


       if self.set:

           return self.current_patient.create_note(text)

       else:

           raise NoCurrentPatientException("cannot create note without a valid current patient")


   # checks if user is logged in and current patient is set, rest is in note_dao_pickle

   def search_note(self, code):

       if not self.logged_in:

           raise IllegalAccessException("cannot search note without logging in") 


       if self.set:

           return self.current_patient.search_note(code)

       else:

           raise NoCurrentPatientException("cannot search note without a valid current patient")


   # checks if user is logged in and current patient is set, rest is in note_dao_pickle

   def retrieve_notes(self, txt):

       if not self.logged_in:

           raise IllegalAccessException("cannot retrieve note without logging in")

       if self.set:

           return self.current_patient.retrieve_notes(txt) 

       else:

           raise NoCurrentPatientException("cannot retrieve note without a valid current patient")


   
   # checks if user is logged in and current patient is set, rest is in note_dao_pickle  

   def update_note(self, code, text):

       if not self.logged_in:

           raise IllegalAccessException("cannot update note without logging in")

       if self.set:

           return self.current_patient.update_note(code, text)

       else:

           raise NoCurrentPatientException("cannot update note without a valid current patient")


   
   # checks if user is logged in and current patient is set, rest is in note_dao_pickle

   def delete_note(self, code):

       if not self.logged_in:

           raise IllegalAccessException("cannot delete note without logging in")

       if self.set:

           return self.current_patient.delete_note(code)

       else:

           raise NoCurrentPatientException("cannot delete note without a valid current patient")


   
   # checks if user is logged in and current patient is set, rest is in note_dao_pickle

   def list_notes(self):

       if not self.logged_in:

           raise IllegalAccessException("cannot list notes without logging in")

       if self.set:

           return self.current_patient.list_notes()

       else:

           raise NoCurrentPatientException("cannot list notes without a valid current patient")
