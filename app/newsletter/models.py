import re


class UserEmail:
    
    email_pattern = re.compile('^[a-z]+@[a-z]+\\.[a-z]{1,3}$')
    
    def __init__(self, email = None):
        self.__email = email
        
    @property
    def email(self):
        if self.__is_valid():
            return self.__email
        else:
            return None
        
    def __is_valid(self):
        email_matched = self.email_pattern.match(self.__email)
        return email_matched is not None
        