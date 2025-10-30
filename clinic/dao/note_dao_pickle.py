from clinic.note import Note

import time

from pickle import load, dump

class NoteDAOPickle:

# this is the initialization method for NoteDAOPickle
# it initializes all the fields to perform operations on notes
# when autosave is on it will load the notes_collection with a certain patient's .dat file containing the encoded notes
   def __init__(self, phn, autosave):

       self.autosave = autosave

       self.phn = phn

       self.filename = f'clinic/records/{self.phn}.dat'

       self.notes_collection = []

       self.note_counter = 0

       if self.autosave:

           try:

               with open(self.filename, 'rb') as file:

                   

                   self.notes_collection = load(file)

                   self.note_counter = len(self.notes_collection)

           except (FileNotFoundError):

               self.notes_collection = []

       else:

           self.notes_collection = []

       

       

 #The search_note method uses a for loop to sift through the patient record's list_of_notes and checks if the note's code is equal to the code passed in the argument when the condition is met it returns said note.

   def search_note(self, key):


       for note in self.notes_collection:


          if key == note.code:


              return note

        
 #The create_note method increments the counter that represents an increase in the amount of notes and then initializes a new note and appends the note to the patient record's list_of_notes.
 # if autosave is on create_note will dump the collection of notes with the new note into the .dat file
   def create_note(self, text):
      
      self.note_counter += 1

      new_note = Note(self.note_counter, text)


      self.notes_collection.append(new_note)

      

      if self.autosave:

          with open(self.filename, 'wb') as file:

              dump(self.notes_collection, file)



      return new_note


       
#The retrieve_notes method uses a nested for loop to sift through each word in every note and see if the keyword is found in the note, if it is found it will append said note to a list of retrieved notes.
   def retrieve_notes(self, search_string):
       
      retrieved_list = []
      for note in self.notes_collection:


          for word in note.text.split():


              if search_string in word:


                  retrieved_list.append(note)

      return retrieved_list


#The update_note method will check if a note containing the code passed is in it's list of notes and if so will change said note's text to the text passed and return true. If the code is not found in the list of notes it will return false.
#if autosave is on the notes collection with the specific note updated will be dumped into the .dat file
   def update_note(self, key, text):

      if self.search_note(key):


         self.search_note(key).text = text  

         self.search_note(key).timestamp = time.time()

         if self.autosave:

             with open(self.filename, 'wb') as file:

                 dump(self.notes_collection, file)

         return True


      return False


       
# The delete_note method will check if there exists a note containing passed code and if so will remove said note from the list, and decrement the counter. It will return true if a note was found and the operations were executed and false if no note was found.
#  if autosave is on the notes_collection with the note removed will be dumped into the .dat file
   def delete_note(self, key):

       note_to_delete = self.search_note(key)

       if note_to_delete:

           self.notes_collection.remove(note_to_delete)

           if self.autosave:

               with open(self.filename, 'wb') as file:

                   dump(self.notes_collection, file)

           return True


       else:


           return False


    
 # The list_notes method will append all of the patient records list_of_notes notes and returns the new list of notes reversed
   def list_notes(self):

      new_list_of_notes = []


      for notes in self.notes_collection:


          new_list_of_notes.append(notes)


      return new_list_of_notes[::-1]