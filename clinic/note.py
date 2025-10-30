import time 
class Note:
    
    # this is notes perameters
    def __init__(self, code, text):
        self.code = code
        self.text = text
        current_time = time.localtime()

        # Format current time as a string
        formatted_time = time.strftime("%Y-%m-%d %H:%M:%S", current_time)
        self.timestamp = formatted_time
      
    # returns equality of two notes  
    def __eq__(self, other):
        return self.code == other.code and self.text == other.text
        
    # returns string representation of note
    def __str__(self):
        return f"Note has code {self.code} including this message {self.text} and was last modified at this time {self.timestamp}"

        
