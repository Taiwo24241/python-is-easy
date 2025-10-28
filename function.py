#Function
# def taiwo():
#     print("hello")
#     print("Good evening")
#     print("How are you doing today")
# taiwo()

#Building a calculator
print("Welcome to my calculator")
def calculator():
    print("What do you want to do?")
    menu = input(" 1. add 2. sub. 3. mul 4. Div: ")
    if( menu == "1"):
        add() 
    elif(menu == "2"):
        sub()
    elif(menu == "3"):
        mul()
    elif(menu == "4"):
        div()
    else:
        print("Invalid input")
    print("Do you want to do any other thing? ")
    proceed = input(" yes / no? ")
    if proceed == "yes":
        calculator()
    else:
        print("byeeee!")



def add():
    first_num = float(input("Enter first number: "))
    second_num = float(input("Enter second number: "))
    result = first_num + second_num
    print(result)
def sub():
    first_num = float(input("Enter first number: "))
    second_num = float(input("Enter second number: "))
    result = first_num - second_num
    print(result)
def mul():
    first_num = float(input("Enter first number: "))
    second_num = float(input("Enter second number: "))
    result = first_num * second_num
    print(result)
def div():
    first_num = float(input("Enter first number: "))
    second_num = float(input("Enter second number: "))
    result = first_num / second_num
    print(result)
calculator()