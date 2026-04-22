# Створіть список чисел від 1 до 20. Виведіть на екран кожне число та його квадрат.

numbers = list(range(1, 21))

for number in numbers:
    print("Число:", number, "Квадрат:", number ** 2)