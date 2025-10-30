import json
from clinic.patient import Patient 

# this is the patient decoder we use to decode patients from the json file 
class PatientDecoder(json.JSONDecoder):
    # this ensures json.load can be used correctly with the patient decoder
    def __init__(self, *args, **kwargs):
        super().__init__(object_hook=self.object_hook, *args, **kwargs)
        
    # the object_hook method will take a patient dictionary from the json file and turn into a patient object     
    def object_hook(self, dct):
        if '__type__' in dct and dct['__type__'] == 'Patient':
            return Patient(dct['phn'], dct['name'], dct['birth_date'], dct['phone'], dct['email'], dct['address'], autosave=True)
        
        return dct