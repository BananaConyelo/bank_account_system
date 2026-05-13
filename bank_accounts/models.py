from django.db import models

# Create your models here.

class Account(models.Model):
    name = models.CharField(max_length=100)
    _balance = models.FloatField(default=0)

    def __str__(self):
        return self.name

    #INSTANCE METHOD
    def display_info(self):
        return f'Account of {self.name} has balance {self._balance}'
    
    #BEHAVIOR METHOD
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save()
        else:
            return "Deposit amount must be positive"
    
    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            self.save()
        else:
            return "Insufficient funds"

    #SETTER AND GETTER
    def get_balance(self):
        return self._balance
    
    def set_balance(self, amount):
        if amount >= 0:
            self._balance = amount
            self.save()
        else:
            return "Balance cannot be negative"
    