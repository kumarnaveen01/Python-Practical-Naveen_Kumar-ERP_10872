#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 3, Q.No. 3.1

class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, balance):
        self._account_number = acc_no
        self.__balance = balance
        self.transaction_history = ["Account Created"]

        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transaction_history.append("Deposited: " + str(amount))
            print("Amount Deposited Successfully!")
        else:
            print("Invalid Amount!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            self.transaction_history.append("Withdrawn: " + str(amount))
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance or Invalid Amount!")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount

            self.transaction_history.append("Transferred: " + str(amount))
            other.transaction_history.append("Received: " + str(amount))

            print("Transfer Successful!")
        else:
            print("Transfer Failed!")

    def show_balance(self):
        print("Account Number:", self._account_number)
        print("Balance:", self.__balance)

    def show_history(self):
        for t in self.transaction_history:
            print(t)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate
        print("Interest Rate Updated!")

    @staticmethod
    def validate_account(acc_no):
        return acc_no.isdigit() and len(acc_no) == 10


accounts = {}

while True:
    print("\n===== BANK MENU =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    ch = input("Enter Choice: ")

    if ch == "1":
        acc = input("Enter 10 digit account number: ")

        if BankAccount.validate_account(acc) and acc not in accounts:
            balance = float(input("Enter Initial Balance: "))

            if balance >= 0:
                accounts[acc] = BankAccount(acc, balance)
                print("Account Created!")
            else:
                print("Invalid Balance!")
        else:
            print("Invalid or Duplicate Account Number!")

    elif ch == "2":
        acc = input("Enter Account Number: ")

        if acc in accounts:
            amount = float(input("Enter Amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account Not Found!")

    elif ch == "3":
        acc = input("Enter Account Number: ")

        if acc in accounts:
            amount = float(input("Enter Amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account Not Found!")

    elif ch == "4":
        a1 = input("Sender Account: ")
        a2 = input("Receiver Account: ")

        if a1 in accounts and a2 in accounts and a1 != a2:
            amount = float(input("Enter Amount: "))
            accounts[a1].transfer(accounts[a2], amount)
        else:
            print("Invalid Accounts!")

    elif ch == "5":
        acc = input("Enter Account Number: ")

        if acc in accounts:
            accounts[acc].show_balance()
        else:
            print("Account Not Found!")

    elif ch == "6":
        acc = input("Enter Account Number: ")

        if acc in accounts:
            accounts[acc].show_history()
        else:
            print("Account Not Found!")

    elif ch == "7":
        rate = float(input("Enter New Interest Rate: "))
        if rate >= 0:
            BankAccount.update_interest(rate)
        else:
            print("Invalid Rate!")

    elif ch == "8":
        print("Total Accounts:", BankAccount.total_accounts)

    elif ch == "9":
        print("Thank You for Using Bank System!")
        break

    else:
        print("Invalid Choice!")


