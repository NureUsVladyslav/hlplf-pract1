# Створіть функцію, яка приймає список чисел та повертає новий список, 
# який містить лише парні числа.

def get_even_numbers(numbers):
    even_numbers = []

    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)

    return even_numbers

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = get_even_numbers(my_list)

print("Початковий список:", my_list)
print("Парні числа:", result)