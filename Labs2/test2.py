salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

# TODO Рассчитайте подушку безопасности, чтобы протянуть 10 месяцев без долгов
total_spend = 0
current_spend = 0
month_count = 0
while month_count < months:
    current_spend = spend * ((1+increase) ** month_count)
    total_spend += (current_spend - salary)
    if month_count > months:
        break
    month_count += 1

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", int(total_spend))
