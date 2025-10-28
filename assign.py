 #assignment -- if the age entered is 18 and above print out you are eligible to vote. less than 18 
    #cannot vote. send it to this email address teckinuk@gmail.com

# age = int(input("Enter your age- "))
# if( age >= 18):
#     print("You are eligible to vote")
# else:
#     print("you are ineligible to vote")


# a = 2
# if(a < 12):
#     print("First")
# elif(a < 5):
#     print("Second")
# elif(a < 3):
#     print("Third")
# else:
#     print("Last")
# if(a == 2):
#     print("Fourth")

# Classwork
# print("Signup")
# username = input("Enter your username: ")
# password = input("Enter your password: ")
# print("Signup Successful")
# repeat_username = input("Enter your username: ")
# repeat_password = input("Enter password: ")
# if(username != repeat_username):
#     print("Incorrect Username")
# elif(password != repeat_password):
#     print("Incorrect password")
# elif(username == repeat_username and password == repeat_password):
#     print("Login Successful")

# if(username == repeat_username and password == repeat_password):
#     print("Login Successful")
# else:
#     print("incorrect Login details")

# Assignmet
# print("Welcome to a new session")
# print("Find out your grade")
# user_score = int(input("Enter your score - "))
# if(user_score < 0):
#     print("out of range")
# elif(user_score == 0 or user_score <= 39):
#     print("Fail")
# elif(user_score == 40 or user_score <= 44):
#     print("Poor")
# elif(user_score == 45 or user_score <= 49):
#     print("Fair")
# elif(user_score == 50 or user_score <= 59):
#     print("Average")
# elif(user_score == 60 or user_score <= 69):
#     print("Good")
# elif(user_score == 70 or user_score <= 100):
#     print("Excellent")
# else:
#     print("Out of range")

# else:
#     print("Out of range")

#function assignment
# print("Welcome to My BMI Calculator")
# def bmi_cal():
#     client_weight = float(input("Enter your weight: "))
#     Client_height = float(input("Enter your height: "))
#     bmi = (client_weight / Client_height) * Client_height
#     if(bmi < 18):
#         print("Under weight")
#     elif(bmi <= 25):
#         print("Normal weight")
#     elif(bmi <= 30):
#         print("Over weight")
#     elif(bmi > 30):
#         print("Obese")
#     else:
#         print("Invalid data entry")
#     another_bmi = input("Do you want to calculate another BMI? yes / no ")
#     if( another_bmi == "yes"):
#         bmi_cal()
#     else:
#         print("Ciaooooo")
# bmi_cal()

#Assignment
print("TMO BANK")
acct_bal = float(input("Enter your account balance: "))
def bank_app():
    print("Which of our service will you like to try out? ")
    menu = input("1. deposit 2. Withdraw 3. Show balance: ")
    if (menu == "1"):
        deposit()
    elif (menu == "2"):
        withdraw()
    elif (menu == "3"):
        print(acct_bal) 
    else:
        print("Invalid menu number")
    second_req = input("Do you want to run want to do any other thing? Yes / No: ")  
    if (second_req == "Yes"):
        bank_app()
    else:
        print("Thanks for Banking with us")
    

def deposit():
    global acct_bal   
    amount = float(input("Enter amount: "))
    acct_bal = acct_bal + amount
    print(acct_bal)
def withdraw():
    global acct_bal
    amount = float(input("Enter amount: "))
    if (amount >= 40000):
            print("Insuficient balance")
    else: 
        acct_bal = acct_bal - amount
    print("You have a total of ; ", acct_bal) 

bank_app()