def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "Error, Division by zero"
    return a//b
def mod(a,b):
    if b==0:
        return "Error, Division by zero"
    return a%b

while True:
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulo")


    choice = input("Enter your choice: (1/2/3/4/5/6): ")
    if choice not in ['1', '2', '3', '4', '5']:
        print("Invalid choice")
        continue
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))

    if choice == '1':
        print("Result :",add(num1,num2))
    elif choice == '2':
        print("Result: ",sub(num1,num2))
    elif choice == '3':
        print("Result :",mul(num1,num2))
    elif choice == '4':
        print("Result :",div(num1,num2))
    elif choice == '5':
        print("Result :",mod(num1,num2))

    again=input("Do you want to calculate again? (y/n): ")
    if again.lower != "y":
        print("Thankyou for using calculator")
        break
