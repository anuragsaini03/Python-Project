#Budget tracker Application

from datetime import datetime

class BudjetTracker:
    def __init__(self, transaction_data, description, amount, type):
        self.transaction_data = transaction_data
        self.descriptio = description
        self.amount = amount
        self.type = type

class Transaction:
    def __init__(self, data, description, amount, type):
        self.data = data
        self.description = description
        self.amount = amount
        self.type = type

class Budget:
    def __init__(self):
        self.transction = []

    def add_transaction(self, transaction):
        self.transction.append(transaction)

    def calculate_income(self):
        return sum(t.amount for t in self.transction if t.type == 'income')
    
    def calculate_expences(self):
        return sum(t.amount for t in self.transction if t.type == 'expense')
    
    def calculate_saving(self):
        return self.calculate_income() - self.calculate_expences()
    
    def add_transaction(transaction, amount, category):
        transaction.append(category)

    def calculate_budget(tranaction):
        income = 0
        expenses = 0
        # for amount: category in tranaction:
            # if category = 'income':
        

    # def calculate_income(self):
    #     return sum(t for t in self.transction
    #                if t > 0)
    # def calculate_expenses(self):
    #     return sum(t for t in self.transction)
    # def calculate_savings(self):
    #     return self.calculate_income
    
    
    
    
    # #incomplete
    

