import re


class UserEmail:
    
    email_pattern = re.compile('^[a-z]+@[a-z]+\\.[a-z]{1,3}$')
    
    def __init__(self, email = None, avatar = None):
        self.__email = email
        self.__avatar = avatar
    
    @property
    def avatar(self):
        return self.__avatar
    
    @property
    def email(self):
        if self.__is_valid():
            return self.__email
        else:
            return None
        
    def __is_valid(self):
        email_matched = self.email_pattern.match(self.__email)
        return email_matched is not None


        
class UserSubscribed(UserEmail):
    
    def __init__(self, email = None, subscription_date = None):
        super().__init__(email=email)
        self.__subscription_date = subscription_date
    
    @property
    def subscription_date(self):
        return self.__subscription_date
    
    @subscription_date.setter
    def subscription_date(self, value):
        if value:
            self.__subscription_date = value