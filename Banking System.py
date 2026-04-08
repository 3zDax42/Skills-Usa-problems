import datetime

class Bank:
    def __init__(self, Name):
        self.Name = Name
        self.Accounts = []

    def In_Bank(self):
        while True:
            print(f"You are in {self.Name}\n")
            self.Action = input(f"Would you like to create or log into an account? Press 1 to create new account, 2 to log into a pre-existing account, or 3 to leave the bank? ")
            
            if self.Action == "1": 
                # Gathers all the information to create an account and makes one, you are automaticaly put in it
                Account_Information = []
                Account_Information.append(input(f"Please enter your full name: "))
                Account_Information.append(input(f"Please enter your password: "))
                Account_Information.append(int(input(f"Please enter the amount of money you would like to deposit as your inital deposit: ")))
                self.Accounts.append(Bank_Account(Account_Information[0], Account_Information[1], Account_Information[2]))
                self.Accounts[-1].In_Account()
            
            elif self.Action == "2":
                # Enters into a pre - existing account
                Name = input(f"What is the name on the account?")
                for _ in self.Accounts:
                    if _.Account_Name == Name:
                        Password = input(f"What is the password on this account?")
                        if _.Password == Password:
                            _.In_Account()
                    else:
                        print(f"There is no account by that name.")

            elif self.Action == "3": 
                # Exits the bank and ends the program
                break


class Bank_Account:
    def __init__(self, Account_Name, Password, Money): # Basic information about account is gathered
        self.Account_Name = Account_Name
        self.Password = Password
        self.Money = Money
        self.Date = f"{datetime.datetime.today():%B %d, %Y}" # using datetime to get the date
        self.History = [f"Account created with {self.Money}$ as inital balance   {self.Date}"] # Starts with the creation of the account

    def In_Account(self):
        while True: # Basic loop for when your in the account
            print(f"\nAccount Name: {self.Account_Name}      {self.Date}\n")
            print(f"Current balance: {self.Money} \n")
            self.Action = input(f"Press 1 to log out, 2 to veiw your accounts transaction history, 3 to deposit money, or 4 to withdraw money ")
            
            if self.Action == "1":
                print(f"Logging out...")
                break

            elif self.Action == "2":
                self.View_History()

            elif self.Action == "3":
                self.Deposit()

            elif self.Action == "4":
                self.Withdraw()

    def View_History(self): # Prints out all of the history of the account
        print()
        for _ in self.History:
            print(_)
        input() # added so that the text doesn't disapear under the other text

    def Deposit(self): # Puts money in the account
        Money = int(input(f"Money to be deposited: "))
        self.Money += Money
        self.History.append(f"Deposited {Money}$ to account bringing total balance to {self.Money}$   {self.Date}")
        input(f"Total balance: {self.Money}$")

    def Withdraw(self): # Takes money out of the account
        Money = int(input(f"Money to be withdrawn: "))
        if self.Money - Money < 0:
            input(f"You cannot with your money as your balance would go into the negatives.")
            self.History.append(f"Tried to overdraw balance   {self.Date}")
        else:
            self.Money -= Money
            self.History.append(f"Withdrawed {Money}$ to account bringing total balance to {self.Money}$   {self.Date}")
            input(f"Total balance: {self.Money}$")


Bank_One = Bank("Whovill Bank")
Bank_One.In_Bank()