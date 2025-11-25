balance = 0

def main():
    deposit(50)
    withdraw(500)
    print ("balance:", balance)
    
def deposit(n):
    global balance
    balance += n 
    
def withdraw(n):
    global balance
    balance -= n
    
if __name__ == "__main__":
    main()