import string
import random 

characters = list(string.ascii_letters + string.digits + "!@#$%^&*()_+")# creating  a list of all possible  characters
 
def pass_gen():
    try:
        pass_length = int(input("Enter how long password you want to be? "))# storing the length of password required by user 
    except ValueError:
        print("Please enter a valid number.")
        return

    random.shuffle(characters)
    if pass_length <= 0:
        print("Password length must be at least 1.")
    elif pass_length <= 32:
        password = []
        for x in range(pass_length):
            password.append(random.choice(characters))
        random.shuffle(password)
        password = "".join(password)
        print(password)
    else:
        print("PASSWORD CAN NOT BE MORE THAN 32 DIGITS")
    
option = input("Do you want to generate the password (Yes/No) ").strip().lower()
if option == "yes":
    pass_gen()
elif option == "no":
    print("PROGRAM ENDED")
    quit()
else:
    print("INVALID INPUT")