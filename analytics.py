from  finance import*
def get_balance():
   show_balance()

def sum_incomes():
    sum = 0
    for income in incomes:
        sum += income["sum"]
    print("Общий доход:",sum)

def sum_expenses():
    sum = 0
    for expense in expenses:
        sum += expense["sum"]
    print("Общий расход:",sum)

def biggest_expense():
    biggest = expenses[0]["sum"]
    for i in range(len(expenses)):
         if expenses[i]["sum"] > biggest:
            biggest = expenses[i]["sum"]
    print("Самая большая трата:", biggest,"(",expenses[i]["category"],")")

def avg_expense():
    sum = 0
    for i in range(len(expenses)):
        sum += expenses[i]["sum"]
    print("Cредний расход:", sum/len(expenses))

def search():
    name_income = input("Введите категорию доходов(зп,аванс): ")
    list_category = []
    for i in range(len(incomes)):
         if name_income == incomes[i]["category"]:
            list_category.append(incomes[i])
    print(list_category)

    name_expense = input("Введите категорию расходов(еда,одежда,обувь): ")
    list_category2 = []
    for i in range(len(expenses)):
         if name_expense == expenses[i]["category"]:
            list_category2.append(expenses[i])
    print(list_category2)

    
