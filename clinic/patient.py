from clinic.patient_record import PatientRecord

import time


class Patient:

    #initializes a patient with all of it's info and initializes a patient record with patient's phn and the autosave value

   def __init__(self, phn, name, birth_date, phone, email, address, autosave=False):

       self.phn = phn

       self.name = name

       self.birth_date = birth_date

       self.phone = phone

       self.email = email

       self.address = address

       self.autosave = autosave

       self.patient_record = PatientRecord(self.phn, self.autosave)

      

# checks if every value between two patients are equal
   def __eq__(self, other):

       flag1 = (self.phn == other.phn)

       flag2 = (self.name == other.name)

       flag3 = (self.birth_date == other.birth_date)

       flag4 = (self.phone == other.phone)

       flag5 = (self.email == other.email)

       flag6 = (self.address == other.address)

       return flag1 and flag2 and flag3 and flag4 and flag5 and flag6

     

   # returns a string representation of patient

   def __str__(self):

       return f"Patient class has phn: {self.phn}, name: {self.name}, birth_date: {self.birth_date}, phone: {self.phone}, email: {self.email}, address: {self.address}"


   def get_phn(self):

       return self.phn

       

   def set_phn(self, other):

       self.phn = other

       

   def get_name(self):

       return self.name

   

   def set_name(self, other):

       self.name = other

       

   def get_birth_date(self):

       return self.birth_date

       

   def set_birth_date(self, other):

       self.birth_date = other

       

   def get_phone(self):

       return self.phone

       

   def set_phone(self, other):

       self.phone = other

       

   def get_email(self):

       return self.email

       

   def set_email(self, other):

       self.email = other

       

   def get_address(self):

       return self.address

       

   def set_address(self, other):

       self.address = other

       
 # sets all of one patient's values to anothers
   def set_patient(self, other):

       self.phn = other.phn

       self.name = other.name

       self.birth_date= other.birth_date

       self.phone = other.phone

       self.email = other.email

       self.address = other.address

       
 # check note_dao_pickle
   def create_note(self, txt):

       return self.patient_record.create_note(txt)

   
 # check note_dao_pickle
   def search_note(self, code):

       return self.patient_record.search_note(code)

   
 # check note_dao_pickle
   def retrieve_notes(self, txt):

       return self.patient_record.retrieve_notes(txt)

   
 # check note_dao_pickle
   def update_note(self, code, text):

       return self.patient_record.update_note(code, text)

   
 # check note_dao_pickle
   def delete_note(self, code):

       return self.patient_record.delete_note(code)

   
 # check note_dao_pickle
   def list_notes(self):

       return self.patient_record.list_notes()

       