balance = 0
incomes = [] # доходы
expenses = [] # расходы

def add_incomes():
    global balance
    global incomes
    sum_income = int(input("Сумма дохода: "))
    if sum_income > 0:
        category = input("Категория: ") 
        income = {} # доход
        income["sum"] = sum_income
        income["category"] = category
        incomes.append(income)
        balance += sum_income
        print("Доход добавлен")
        # print(balance)
    else:
        print("Сумма дохода меньше либо равна 0")
    

def add_expenses():
    global balance
    global expense
    sum_expense = int(input("Сумма расхода: "))
    if sum_expense > 0:
        category = input("Категория: ")
        expense = {} # расход
        expense["sum"] = sum_expense
        expense["category"] = category
        expenses.append(expense)
        balance -= sum_expense
        print("Расход добавлен")
        # print(balance)
    else:
         print("Сумма расхода меньше либо равна 0")

def view_transactions():
    print("Доходы:",incomes)
    print("Расходы:",expenses)
def show_balance():
    print("Баланс:", balance)

