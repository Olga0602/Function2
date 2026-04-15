from  finance import*
from  analytics import*
try:
      action = 0
      while True:
            action = int(input("""--- Финансовый трекер ---
      1. Добавить доход
      2. Добавить расход
      3. Показать баланс
      4. История операций
      5. Аналитика
      6. Поиск по категории                        
      7. Выход                                                
      Выберите действие(1/2/3/4/5/6/7): """))
            
            if action == 1:
                  add_incomes()
            elif action == 2:
                  add_expenses()
            elif action == 3:
                  get_balance()
            elif action == 4:
                  print("Список доходов:",incomes)
                  print("Список расходов:",expenses)
            elif action == 5:
                  get_balance()
                  sum_incomes()
                  sum_expenses()
                  biggest_expense()
                  avg_expense()
            elif action == 6:
                  search()
            elif action == 7:
                  print("Выход из программы")
                  break
            else:
                  print("Выбрано не верное действие")
except ValueError:
    print("Введено не число")
except:
      print("Ошибка")