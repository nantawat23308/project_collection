email = input("What is you email:").strip()

username, domain = email.split("@")

if username and "."in domain:
    print("Valid")
    
else:
    print("Invalid")
    
    