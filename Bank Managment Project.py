from pathlib import Path
import json
import random
import string
class Bank:
    __database = "data.json"
    data = []
    try:
        if Path(__database).exists():
            with open(__database) as fs:
                data = json.loads(fs.read())
    except Exception as err:
        print(f"Error occured as {err}")

    @classmethod
    def update_data(cls):
        with open(cls.__database, 'w') as fs: 
            json.dump(cls.data,fs)
    
    @classmethod
    def Generate_account(cls):
        alpha = random.choices(string.ascii_letters,k=4)
        digit = random.choices(string.digits,k=8)
        id = alpha + digit
        random.shuffle(id)
        return "".join(id)


    def createuser(self):
        info = {
            "name": input("Enter your name: "),
            "email": input("Enter your email: "),
            "age": int(input("Enter your age: ")),
            "phonenumber": int(input("Enter your phone number: ")),
            "pin": input("Enter your pin: "),
            "AccountNo.":Bank.Generate_account(),
            "balance": 0
        }

        if info["age"] < 18:
            print("Your account cannot be created. You are not balik...")

        elif len(str(info["phonenumber"])) != 10 or len(info["pin"]) != 4:
            print("Invalid input. Please try again later...")

        else:
            print(f"Please keep your account number safe: {info['AccountNo.']}")
            Bank.data.append(info)
            Bank.update_data()
    

    def Deposite_money(self):
        Ac = input("Please enter your account number: ")
        pin = input("Enter your 4 digit pin: ")
        for i in Bank.data:
            if i["AccountNo."] == Ac and i["pin"] == pin:
                userdata = i
                break
        user_data = [i for i in Bank.data if i["AccountNo."]==Ac and i["pin"]==pin]
        if not user_data:
            print("Sorry no data found for this user")
        else:
            amount = int(input("Enter your amount: "))
            if amount < 0:
                print("Amount is 0")
            elif amount > 10000: 
                print("Amount is greater than 10,000")
            else:
                user_data[0]["balance"] += amount
                Bank.update_data()
                print("Money updated successfully")
        
    def Withdraw_money(self):
        Ac = input("Please enter your account number: ")
        pin = int(input("Enter your 4 digit pin: "))
        
        user_data = [i for i in Bank.data if i["AccountNo."]==Ac and i["pin"]==pin]
        if user_data==False:
            print("Sorry no data found for this user")
            
        else:
            amount = int(input("Enter your amount to  withdraw: "))
            if amount < 0:
                print("Amount is 0")
            elif amount > 10000: 
                print("Amount is greater than 10,000")
            else:
                if user_data[0]["balance"]  < amount:
                    print("Insufficient fund!")
                else:
                    user_data[0]["balance"] -= amount
                    Bank.update_data()
                    print("Money Withraw Successfully!")

    def details(self):
        Ac = input("Enter your account number: ")
        pin = input("Enter your pin: ")
        user_data = [i for i in Bank.data if i["AccountNo."]==Ac and i["pin"]==pin]
        if user_data == False:
            print("No user found for this account number!")
        else:
            for i in user_data[0]:
                print(f"{i} -> {user_data[0][i]}")


    def update_details(self):
        user_data=[i for i in Bank.data if i["Account no."]]==Ac and i["pin"]
        if not user_data:
            print("no user data found for this account number!")

        else:
          print("you cannot change your account number")
          print("Noe update your details and skip it if you don't want to change")
          newdata={
            "name":input("Enter your namne"),
            "age":(input("Enter your age")),
            "email":input("Enter your email id"),
            "pin": input("Enter your pin"),
            "phone number":(input("Enter your phone number"))
         }
          
        #if new_data["phonenumber"]==user_data[0]["pin"]

        

bank = Bank()
check = int(input("""
Press 1 to create a bank account: 
Press 2 for depositing money: 
Press 3 for withdraw money:
Press 4 to view your details:
                  
Give your Response:
"""))

if check == 1:
    bank.createuser()

if check == 2:
    bank.Deposite_money()

if check == 3:
    bank.Withdraw_money()

if check == 4:
    bank.details()