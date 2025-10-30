import json
from clinic.patient import Patient
# this is the patient encoder class we use to correctly encode patients into the json file
class PatientEncoder(json.JSONEncoder):
    # the default method will turn a patient object into a dictionary that json can work with
    def default(self, obj):
        if isinstance(obj, Patient):
            return {"__type__": "Patient", 
                    "phn": obj.phn, 
                    "name": obj.name, 
                    "birth_date": obj.birth_date, 
                    "phone": obj.phone, 
                    "email": obj.email, 
                    "address": obj.address
                    }
        
        return super().default(obj)
    