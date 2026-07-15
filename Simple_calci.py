def add(a,b):
    answer = a+b
    print(answer)
    return answer

def Subtract(a,b):
    answer = a-b
    print(answer)
    return answer

def divide(a,b):
    answer = a/b
    print(answer)

    return answer

def Multiply(a,b):
    answer = a*b
    print(answer)

    return answer


print("A: Addition")
print("S: Subtract")
print("D: Divide")
print("M: Multiply")
print('E: Exit')

choice =input("Enter your choice")

if choice == "A" or choice == "a" :
    print("Addition")
    a=int(input("Enter first number"))
    b=int(input("enter second number"))
    add(a,b)
elif choice == "s" or choice == "S" :
    print("Subtraction")
    a=int(input("Enter first number"))
    b=int(input("enter second number"))
    Subtract(a,b)
elif choice == "D" or choice == "d" :
    print("Dvision")
    a=int(input("Enter Dividend number"))
    b=int(input("enter Divisor number"))
    divide(a,b)
elif choice == "m" or choice == "M" :
    print("Multipicattion")
    a=int(input("Enter first number"))
    b=int(input("enter second number"))
    Multiply(a,b)

else:
    print("Program Ended")
    exit()




