from clinic.note import Note
from clinic.dao.note_dao_pickle import NoteDAOPickle
import time
class PatientRecord:

   
    #This is the initializer method that takes the phn of the patient, and initializes NoteDAOPickle with the phn and the autosave value
   def __init__(self, phn, autosave):

       self.phn = phn
       self.autosave = autosave
       self.note_dao_pickle = NoteDAOPickle(self.phn, self.autosave)

      
    # check note_dao_pickle
   def create_note(self, text):

       return self.note_dao_pickle.create_note(text)

          
    # check note_dao_pickle
   def search_note(self, code):

       return self.note_dao_pickle.search_note(code)

 # check note_dao_pickle
   def retrieve_notes(self, txt):

       return self.note_dao_pickle.retrieve_notes(txt)

   
 # check note_dao_pickle
   def update_note(self, code, text):

       

       return self.note_dao_pickle.update_note(code,text)

      
 # check note_dao_pickle
   def delete_note(self, code):

       return self.note_dao_pickle.delete_note(code)

  
 # check note_dao_pickle
   def list_notes(self):
       return self.note_dao_pickle.list_notes()


