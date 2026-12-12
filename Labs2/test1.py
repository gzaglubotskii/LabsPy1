money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

# TODO Посчитайте количество  месяцев, которое можно протянуть без долгов
month_count = 0
while money_capital > 0:
    current_spend = spend * ((1 + increase) ** month_count)
    money_capital = money_capital + salary - current_spend
    if money_capital < 0:
        break
    month_count += 1
print("Количество месяцев, которое можно протянуть без долгов:", month_count)
