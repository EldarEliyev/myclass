import random
import datetime

class BankAccount:
    def __init__(self, account_number: int, owner_name: str, account_type: str, transaction_history: dict = None, is_active: bool = True):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = random.randint(0, 500)
        self.transaction_history = transaction_history if transaction_history is not None else {}
        self.is_active = is_active
        
        self.withdraw_count = 0
        self.transfer_count = 0

    def deposit(self, amount):
        self.balance += amount
        key = f"deposit_{len([k for k in self.transaction_history if k.startswith('deposit')]) + 1}"
        deposit_transaction = {
            "type": "deposit",
            "amount": amount,
            "date": datetime.datetime.now()
        }
        self.transaction_history[key] = deposit_transaction

    def withdraw(self, amount):
        if amount > self.balance:
            print("No withdraw amount.")
        else:
            self.balance -= amount
            self.withdraw_count += 1
            key = f"withdraw_{self.withdraw_count}"
            withdraw_transaction = {
                "type": "withdraw",
                "amount": amount,
                "date": datetime.datetime.now()
            }
            self.transaction_history[key] = withdraw_transaction

    def transfer(self, target_account, amount):
        if amount > self.balance:
            print("Senin balansin kifayet etmir.")
        else:
            self.balance -= amount
            self.transfer_count += 1
            sent_key = f"transfer_sent_{self.transfer_count}"
            transfer_sent = {
                "type": "transfer_sent",
                "amount": amount,
                "to": target_account.account_number,
                "date": datetime.datetime.now()
            }
            self.transaction_history[sent_key] = transfer_sent

            # Target hesab balansı və transaction
            target_account.balance += amount
            received_key = f"transfer_received_{self.transfer_count}"
            transfer_received = {
                "type": "transfer_received",
                "amount": amount,
                "from": self.account_number,
                "date": datetime.datetime.now()
            }
            target_account.transaction_history[received_key] = transfer_received

    def account_status(self):
        print(f"Account owner name: {self.owner_name} -> Balance: {self.balance} -> Account number: {self.account_number}")

# İki hesab yaradılır
account1 = BankAccount(account_number=101, owner_name="Eldar", account_type="Checking")
account2 = BankAccount(account_number=102, owner_name="Aysel", account_type="Savings")

# Deposit əməliyyatı
account1.deposit(100)

# Withdraw əməliyyatı
account1.withdraw(50)

# Transfer əməliyyatı
account1.transfer(account2, 30)

# Account status yoxlama
account1.account_status()
account2.account_status()

# Transaction history yoxlama
print(account1.transaction_history)
print(account2.transaction_history)
