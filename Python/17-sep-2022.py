class Account:
    def __init__(self, account_name):
        self.__account_name = account_name
        self.__amount = 0
    
    
    
    
#can't get this functions from out of class
def get_amount(self):
    return self.__amount
    
        


#getter functions
print(Account.get_amount())