# Реалізуйте програму для роботи з API. Використовуйте бібліотеку requests, 
# щоб отримати дані з публічного API та вивести їх на екран.

import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("Дані користувача:")
    print("Ім'я:", data["name"])
    print("Логін:", data["username"])
    print("Email:", data["email"])
    print("Місто:", data["address"]["city"])
else:
    print("Не вдалося отримати дані з API")