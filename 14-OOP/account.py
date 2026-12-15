class BankAccount:
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        try:
            if amount > 0:
                self.balance += amount
                self.history.append(("depozit", amount))
                print(f"Ugurlu depozit -> {self.owner}")
                return True

            else:
                raise ValueError

        except ValueError:
            print(f"Yanlis depozit meblegi! -> {self.owner}")
            return False

    def withdraw(self, amount):
        try:
            if self.balance >= amount > 0:
                self.balance -= amount
                self.history.append(("withdraw", amount))
                print(f"Pul ugurla cixarildi -> {self.owner}")
                return True

            else:
                raise ValueError

        except ValueError:
            print(f"Kifayet etmeyen balans -> {self.owner}")
            return False

    def transfer(self, other_account, amount):
        try:
            if self.withdraw(amount):
                if other_account.deposit(amount):
                    self.history.append(("transfer", amount, other_account.owner))
                    other_account.history.append(("received", amount, self.owner))
                    print(f"Pul ugurla kocuruldu -> from: {self.owner} to: {other_account.owner}")
                else:
                    self.balance += amount
                    raise ValueError

            else:
                raise ValueError

        except ValueError:
            print("Ugursuz kocurme!")

owner_1 = BankAccount("Lale")
owner_2 = BankAccount("Kamal")

owner_1.deposit(400)
owner_2.deposit(1000)

owner_2.transfer(owner_1, 500)

print(f"{owner_1.owner} istifadecisinin tarixcesi:")
for index, value in enumerate(owner_1.history):
    print(f"{index}. {value}")

print(f"{owner_2.owner} istifadecisinin tarixcesi:")
for index, value in enumerate(owner_2.history):
    print(f"{index}. {value}")
