#byte Bank V1
import os
import random
from datetime import datetime

class bank_account:

    bank_password ="54334511"

    accounts = {}

    total_balance = 0

    online_card = {}

    def __init__(self, name, balance, password):

        self.card = {}

        self.name = name

        bank_account.online_card[name] = str(random.randint(10**10, 10**11 - 1))
        bank_account.online_card[f"{name}:day_of_made"] = datetime.now().strftime("%Y-%m-%d")

        self.card["id"] = bank_account.online_card[name]

        self.card["day_of_made"] = bank_account.online_card[f"{name}:day_of_made"]

        self._password = password
                
        self.history = {}

        self.counter = 0

        self.balance = balance

        bank_account.accounts[name] = self

    @classmethod
    def forget_password(cls, account_name, card_id, day_of_made, last_use):

        account = cls.accounts.get(account_name)
        if account is None:
            print("Account not found.")
            return
        
        if card_id != account.card["id"]:
            print("Wrong card ID.")
            return

        if day_of_made != account.card["day_of_made"]:
            print("Wrong card creation date.")
            return
        

        if last_use != cls.online_card.get(f"{account.name}:operation", ""):
            print("Last operation information is incorrect.")
            return
        
        while True:
            new_password = input("Enter your new 4-digit password: ")

            if len(new_password) == 4 and new_password.isdigit():
                account._password = new_password
                print("Your password has been updated successfully.")
                return
            else:
             print("Password must be exactly 4 digits\n.")

            
             continue
         
    @classmethod
    def bank_info(cls,password):

        if password == cls.bank_password:

            print(cls.accounts)
                                    
            print(f"the bank has:{len(cls.accounts)} accounts")

            cls.total_balance = 0
            
            for value in cls.accounts.values():
            
                cls.total_balance +=value.balance
            
            print(f"Bank's Total Balance Is:{cls.total_balance}")
            return

        print("wrong password")
        return
    
    def __str__(self):

        return f"""account name is {self.name} \n\n current balance is {self.balance}
        \n\n Card information:\n{self.card}\n\nhistory:{self.history}"""

    def __len__(self):

        return(len(bank_account.accounts))
    
    def __add__(self, other,password):

     if password ==bank_account.bank_password:

        return self.balance + other.balance
     
     print("wrong bank password")
     return

    @property
    def history(self):
        return self._history
    @history.setter
    def history(self,value):

        self._history = value

    @property
    def password(self):
            return "This is private information"


    @password.setter
    def password(self, new_password):

     for _ in range(3):

        old = input("Enter your current password: ")

        if old == self._password:
            break

        print("Wrong password.")

     else:
         print("Too many wrong attempts.")
         return

     while len(new_password) != 4 or not new_password.isdigit():
             
             new_password = input("Password must be exactly 4 digits: ")

     self._password = new_password

     print("Password changed successfully.")

     bank_account.online_card["change_password"] = datetime.now().date().isoformat()

     self.card["changing password"] = bank_account.online_card["change_password"]
     return


    @property
    def balance(self):
        return self._balance


    @balance.setter
    def balance(self, value):

       self._balance = value

    


    def deposit(self, value):
         
        self.balance += value
        print(f"Your balance is now ${self._balance}")

        bank_account.online_card[f'{self.name}:{"operation"}'] =f"deposit:{datetime.now().date()}"

        self.card["deposit"] = bank_account.online_card[f'{self.name}:{"operation"}']
        self.counter +=1
        self.history[f"deposit {str(self.counter)}"] = value


    def withdraw(self, value):
    
       while value > self.balance:
            
            value = int(
                input(
                    f"Your balance is ${self.balance}. "
                    f"You can't withdraw ${value}: "
                )
            )

       self.balance -= value
       print(f"Your balance is now ${self._balance}")

       bank_account.online_card[f'{self.name}:{"operation"}'] =f"withdraw:{datetime.now().date()}"

       self.card["withdraw"] = bank_account.online_card[f'{self.name}:{"operation"}']
       self.counter += 1
       self.history[f"Withdraw{str(self.counter)}"] = value


    def transfer(self,value,person):
      
      if self.balance > value:
                person = bank_account.accounts[person]
                person.balance += value

                self.balance -= value
                print(f"{self.name} has Transfered a {value}$ to {person.name}")
                print(f"your balance is now:{self.balance}")

                bank_account.online_card[f'{self.name}:{"operation"}'] =f"transfer to {person.name}:{datetime.now().date()}"
                bank_account.online_card[f'{person.name}:{"operation"}'] =f"transfer from: {self.name}:{datetime.now().date()}"

                self.card["transfer"] = bank_account.online_card[f'{self.name}:{"operation"}']
                person.card["transfer"] = bank_account.online_card[f'{person.name}:{"operation"}']
                self.counter += 1
                person.counter +=1
                self.history[f"Transfer {str(self.counter)} to {person.name}"] = value
                person.history[f"Transfer {str(person.counter)} from {self.name} "] = value

                return

      print(f"you have {self.balance} you can't transfer {value}")
      return
#FUNCTIONALLITY
def isinteger(operation):

    while True:
        try:
            amount = input(f"how much you want to {operation}: ") 
            amount = int(amount) 
            if amount < 0:
                print(f"can't {operation} a negatvvive number")
                continue
            break

        except ValueError:
            print("must be an intger")

    return amount

def create_account():

    name = input("waht is your account name: ")
    while name.isdigit() or name =="":
            
            name = input("Name can't be only digits or empty: ")
    
    while bank_account.accounts.get(name):
           
           name = input("There is already an account with this name: ")
    
    name = name.strip().lower().split()[0]
    password = input("What is your password (4 digits): ")

    while not password or password =="" or len(password) != 4 or not password.isdigit():
    
         password = input("please enter a valid password [6921] :")
    
    while True:
     try:
         balance = int(input("What is your initial balance: "))

         if balance < 0:
            print("Balance can't be negative.")
            continue

         break

     except ValueError:
        print("Balance must be an integer.")

    return bank_account(name, balance, password)


def login():

    name = input("Account name: ")

    password = input("Password: ")

    account = bank_account.accounts.get(name)

    if account and account._password == password:
        return account

    print("Account name or password is wrong")

    forget_password ="no"
    forget_password = input("did you forget you password[yes] [no]: ").lower().strip()

    if forget_password =="yes":

        print("""\n\nsomeone from the bank wil call you in a few secound to ask you a couple of question
        to ensure that your are the owner of the account\n\n""")

        account_name = input("\n\nwhat is your account name examble[ali]: ")

        id = input("what is your id examble[48392017561]: ")

        day_of_made = input("in what date exactly did you make the card examble[2026-07-29]: ")

        last_use = input("when did you last use the card or account examble[transfer from: ahmed:2026-07-29]: ")

        bank_account.forget_password(account_name,id,day_of_made,last_use)

    else:
        return None

    
def menu(client):

    print("\n\n_-_-_-_-_-Welcome to ByteBank_-_-_-_-_-")

    if client:
        print(f"\nLogged in as: {client.name}")
        print("\n1- Deposit")
        print("\n2- Withdraw")
        print("\n3- Transfer")
        print("\n4- Show balance")
        print("\n5- Change password")
        print("\n6- show account")
        print("\n7- Operations History")
        print("\n8- Logout")
        
       

    else:
        print("\n1- Create account")
        print("\n2- Login")
        print("\n3- bank info")
        print("\n4- bank's calculator")

    print("\n0- Exit")

    return input("Choose: ")


def main():

    client = None

    while True:
        os.system("cls")
        choice = menu(client)

        # when nobody is logged in
        if client is None:

            if choice == "1":

                client = create_account()

                print(f"Hello {client.name}")


            elif choice == "2":

                client = login()

                if client:
                    print(f"Welcome back {client.name}")


            elif choice == "0":

                print("Goodbye")
                break

            elif choice == "3":

                private = input("this is the bank's private info you need password:")

                bank_account.bank_info(private)

            elif choice == "4":
                 private = input("this is the bank's private info you need password:")


                 if private != bank_account.bank_password:
                     
                     print("wrong password") 

                 else:
                  one =input("first account you want to sum: ")

                  two = input("secound account you want to sum: ")

                  if one in bank_account.accounts and two in bank_account.accounts:


                      print(f"""Your total of {one}'s balance and {two}'s balance is:
                      {bank_account.accounts[one].__add__(bank_account.accounts[two], private)}""")

                  else:
                     print("accounts not found")

            else:
                print("Invalid choice")
        # when user is logged in
        else:

            if choice == "1":
                
                amount = isinteger("deposit")

                client.deposit(amount)
                
            elif choice == "2":

                amount =  isinteger("withdraw")
                client.withdraw(amount)

            elif choice == "3":

                amount =  isinteger("transfer")

                person =input("the receiving: ")

                if person not in bank_account.accounts:

                    print("account not found") 

                elif person ==client.name:

                    print("cant transfer to your account")

                else:
                 print("type [yes] only to confirm the transfer")

                 answer = input(f"are you sure you want to transfer a {amount}$ to {person}: ")
                
                 if answer.lower() =="yes":
                        client.transfer(amount,person)
                 else:
                     print("transfer is cancelled")

            elif choice == "4":

                print(f"Your balance is ${client.balance}")

            elif choice == "5":

                new_password = input("New password: ")
                client.password = new_password

            elif choice == "8":
                client = None
                print("Logged out successfully")

            elif choice == "7":
                print(f"{client.name}'s history- {client.history}")


            elif choice == "6":
                print(client)
               

            elif choice == "0":
                print("Goodbye")
                break

            else:
                print("Invalid choice")

        input("\nPress Enter to continue...")

if __name__ == "__main__":

    main()
     