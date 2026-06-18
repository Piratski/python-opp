import uuid
from enum import Enum

class Status(Enum):
    FROZEN = "frozen"
    CLOSED = "closed"
    ACTIVE = "active"

class Currency(Enum):
    RUB = "rub"
    USD = "usd"
    EUR = "eur"
    KZT = "kzt"
    CNY = "cny"

class AbstractAccount:
    def __init__(self, uuid, name, balance, status):
        self.uuid = uuid
        self.name = name
        self.balance = balance
        self.status = status

    def deposit(self, amount):
        self.balance += amount
        print(f"Вы успешно пополнили свой счет на {amount}")
    def withdraw(self, amount):
        self.balance -= amount
        print(f"Вы успешно сняли {amount} со счета {self.uuid}")
    def get_account_info(self):
        print(f"Номер счета: {self.uuid}\nДанные о владельце: {self.name}\nБаланс: {self.balance}\nСтатус счета: {self.status}")


class BankAccount:
    def __init__(self, name, balance, status: Status, currency: Currency, uuid = uuid.uuid4()):
        if balance < 0 or balance is str:
            raise InvalidOperationError()
        self.uuid = uuid
        self.name = name
        self.balance = balance
        self.status = status
        self.currency = currency

    def deposit(self, amount):
        if amount < 0 or amount is str:
            raise InvalidOperationError(self.uuid)
        match self.status:
            case "ACTIVE":
                pass
            case "FROZEN":
                raise AccountFrozenError(self.uuid)
            case "CLOSED":
                raise AccountClosedError(self.uuid)
        self.balance += amount
        print(f"Вы успешно пополнили свой счет на {amount} {self.currency}")

    def withdraw(self, amount):
        if amount < 0 or amount is str:
            raise InvalidOperationError(self.uuid)
        match self.status:
            case "ACTIVE":
                pass
            case "FROZEN":
                raise AccountFrozenError(self.uuid)
            case "CLOSED":
                raise AccountClosedError(self.uuid)
        if self.balance < amount:
            raise InsufficientFundsError(self.uuid)
        self.balance -= amount
        print(f"Вы успешно сняли {amount} {self.currency} со счета {self.uuid}")

    def get_account_info(self):
        print(f"Номер счета: {self.uuid}\nДанные о владельце: {self.name}\nБаланс: {self.balance} {self.currency}\nСтатус счета: {self.status}")
class AccountFrozenError(Exception):
    def __init__(self, uuid):
        self.uuid = uuid
    
    def __str__(self):
        return f"Ошибка! Счет {self.uuid} заморожен."

class AccountClosedError(Exception):
    def __init__(self, uuid):
        self.uuid = uuid
    
    def __str__(self):
        return f"Ошибка! Счет {self.uuid} закрыт."

class InvalidOperationError(Exception):    
    def __str__(self):
        return f"Ошибка! Недопустимая операция."

class InsufficientFundsError(Exception):
    def __init__(self, uuid):
        self.uuid = uuid
    def __str__(self):
        return f"На вашем счете не достаточно средств для выполнения этой операции."

def __str__(bancaccount):
    match bancaccount.__class__.__name__:
        case "BankAccount":
            return f"Тип счета: {bancaccount.__class__.__name__}\nСчет номера: {str(bancaccount.uuid)[-4:]}\nДанные о владельце: {bancaccount.name}\nБаланс: {bancaccount.balance} {bancaccount.currency}\nСтатус счета: {bancaccount.status}"
        case "AbstractAccount":
            return f"Тип счета: {bancaccount.__class__.__name__}\nСчет номера: {str(bancaccount.uuid)[-4:]}\nДанные о владельце: {bancaccount.name}\nБаланс: {bancaccount.balance}\nСтатус счета: {bancaccount.status}"


bankacc3 = AbstractAccount("80be9923-ba42-4599-a5bb-5b55011149ed", "Александров Иван", 10000, "active")

bankacc3.deposit(5000)
bankacc3.withdraw(2500)
bankacc3.get_account_info()

bankacc = BankAccount("Александров Иван", 10000, "FROZEN", "RUB")

try:
    bankacc.deposit(5000)
except InsufficientFundsError as e:
    print(e)
except AccountClosedError as e:
    print(e)
except AccountFrozenError as e:
    print(e)

try:
    bankacc.withdraw(2500)
except InsufficientFundsError as e:
    print(e)
except AccountClosedError as e:
    print(e)
except AccountFrozenError as e:
    print(e)

bankacc.get_account_info()

bankacc2 = BankAccount("Александров Роман", 2000, "ACTIVE", "RUB")

try:
    bankacc2.deposit(5000)
except InsufficientFundsError as e:
    print(e)
except AccountClosedError as e:
    print(e)
except AccountFrozenError as e:
    print(e)

try:
    bankacc2.withdraw(15000)
except InsufficientFundsError as e:
    print(e)
except AccountClosedError as e:
    print(e)
except AccountFrozenError as e:
    print(e)
bankacc2.get_account_info()


print(__str__(bankacc2))
print(__str__(bankacc))
print(__str__(bankacc3))
