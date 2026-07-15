def email_slicer():
    print("Welcome to the email slicer")
    print("")

    email= input("Enter your email:")

    (username , Domain)= email.split('@')
    (Domain ,Extension)=Domain.split('.')

    print('USRENAME:', username)
    print("DOOMAIN:", Domain)
    print("EXTENSION:",Extension)
    
email_slicer()