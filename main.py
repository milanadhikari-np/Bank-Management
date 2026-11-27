import json
import random
import string
from pathlib import Path

class Bank:

    database='data.json'
    data=[]

    try:
        if Path(database).exists:
            with open(database) as fs:
                data=json.loads(fs.read())
        else:
            print("No such file exits")

    except Exception as err:
        print(f"An error occured as {err}")

    @classmethod
    def __update(cls):
        with open(Bank.database,'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        alpha=random.choices(string.ascii_letters,k=3)
        num=random.choices(string.digits,k=3)
        spchar=random.choices("!@#$%^&*",k=2)
        id=alpha+num+spchar
        random.shuffle(id)
        return "".join(id)

    def CreateAccount(self):
        info={
            "name":input("Tell your name :- "),
            "age":int(input("Tell your age :-")),
            "email":input("Tell your email :- "),
            "pin":int(input("Tell your 4 digit pin :- ")),
            "accountNo": Bank.__accountgenerate(),
            "balance":0
        }
        if info['age']<18 or len(str(info['pin']))!=4:
            print("Sorry you cannot create your account")
        else:
            print("Your account has been successfully created")
            for i in info:
                print(f"{i}: {info[i]}")
            print("Please note your down your account Number")

        Bank.data.append(info)
        Bank.__update()

    def DepositeMoney(self):
        accnumber=input("Please tell your account Number :-")
        pin=int(input("Please tell your pin aswell :-"))

        userdata=[i for i in Bank.data if i['accountNo']==accnumber and i['pin']==pin]

        if userdata==False:
            print("Sorry no data found")
        else:
            amount=int(input("How much amount you want to deposit:-"))
            if amount>10000 or amount<0:
                print("Sorry your amount is too much you can deposit below 10000")
            else:
                userdata[0]['balance']+=amount
                Bank.__update()
                print("Amount Deposit sucessfully")
                


    def WithdrawMoney(self):
        accnumber=input("Please tell your account Number :-")
        pin=int(input("Please tell your pin aswell :-"))

        userdata=[i for i in Bank.data if i['accountNo']==accnumber and i['pin']==pin]

        if userdata==False:
            print("Sorry no user found")
        else:
            amount=int(input("How much amount you want to withdraw :- "))
            if userdata[0]["balance"]<amount:
                print("Sorry your amount enough Money")
            else:
                userdata[0]['balance']-=amount
                Bank.__update()
                print("Amount Deposit sucessfully")

    def showdetails(self):
        accnumber=input("Please tell your account Number :-")
        pin=int(input("Please tell your pin aswell :-"))
        userdata=[i for i in Bank.data if i['accountNo']==accnumber and i['pin']==pin]
        if userdata==False:
                print("Sorry no user found")
        else:
            print("Your information are: ")
            for i in userdata[0]:
                print(f"{i}:{userdata[0][i]}")

    def UpdateDetials(self):
        accnumber=input("Please tell your account Number :-")
        pin=int(input("Please tell your pin aswell :-"))
    
        userdata=[i for i in Bank.data if i['accountNo']==accnumber and i['pin']==pin]
    
        if userdata==False:
            print("Sorry no data found")
        else:
                print("You cannot change your account number, age and balance. \n")

                print("Fill the details for change and leave empty if no change\n")

                new_name = input("Please tell your name or press Enter for skip:- ")
                new_email = input("Please tell your email or press Enter for skip:- ")
                new_pin=int(input("Please tell you pin or press Enter for skip :- "))


                if new_name:
                    userdata[0]['name'] = new_name

                if new_email:
                    userdata[0]['email'] = new_email

                if new_pin:
                    userdata[0]['pin']=new_pin

                Bank.__update()
                print("Account Details update sucessfully")

    def DeleteAccount(self):
        accnumber=input("Please tell your account Number :-")
        pin=int(input("Please tell your pin aswell :-"))  
        userdata=[i for i in Bank.data if i['accountNo']==accnumber and i['pin']==pin]
        if userdata==False:
                print("Sorry no data found")
        else:
            check=input("Press y if you acutally want to delete account :- ")
            if check=='Y' or check=='y':
                index=Bank.data.index(userdata[0])
                Bank.data.pop(index)
                Bank.__update()
                print("Account deleted successfully")

            else:
                print("Your account has not been deleted")
                
            
        
    



user=Bank()

print("Press 1 for Creating an Account")
print("Press 2 for Depositing money in your Account")
print("Press 3 for Withdrawing money")
print("Press 4 for your Details")
print("Press 5 for Updating your Details")
print("Press 6 for Deleting your Account")

check=int(input("Tell your response :- "))

if check==1:
    user.CreateAccount()

if check==2:
    user.DepositeMoney()

if check==3:
    user.WithdrawMoney()

if check==4:
    user.showdetails()

if check==5:
    user.UpdateDetials()

if check==6:
    user.DeleteAccount()