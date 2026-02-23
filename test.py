import requests
import json

url = "http://127.0.0.1:8000/api/application/"
data = {
    "name": "Иван Петров",
    "phone": "+79991234567",
    "sport_type": "бокс"
}

response = requests.post(url, json=data)
print("Статус:", response.status_code)
print("Ответ:", response.json())