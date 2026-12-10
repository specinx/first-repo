import json
import requests

BASE_URL = "http://127.0.0.1:5000/students"
RESULTS_FILE = "results.txt"

open(RESULTS_FILE, "w", encoding="utf-8").close()


def log(text=""):
    print(text)
    with open(RESULTS_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")


def show(title, response):
    log(f"=== {title} ===")
    log(f"Статус: {response.status_code}")
    log(json.dumps(response.json(), ensure_ascii=False, indent=2))
    log()

show("1. GET: усі студенти (початковий стан)", requests.get(BASE_URL))

new_students = [
    {"first_name": "Іван", "last_name": "Петренко", "age": 19},
    {"first_name": "Марія", "last_name": "Коваленко", "age": 20},
    {"first_name": "Олександр", "last_name": "Шевченко", "age": 48},
]
ids = []
for i, payload in enumerate(new_students, start=1):
    r = requests.post(BASE_URL, json=payload)
    show(f"2.{i} POST: створення студента №{i}", r)
    ids.append(r.json()["id"])  # запоминаем реальные id

first_id, second_id, third_id = ids

show("3. GET: усі студенти", requests.get(BASE_URL))

show("4. PATCH: оновлення віку другого студента",
     requests.patch(f"{BASE_URL}/{second_id}", json={"age": 25}))

show("5. GET: другий студент", requests.get(f"{BASE_URL}/{second_id}"))

show("6. PUT: оновлення третього студента",
     requests.put(f"{BASE_URL}/{third_id}",
                  json={"first_name": "Гена", "last_name": "Мельник", "age": 23}))

show("7. GET: третій студент", requests.get(f"{BASE_URL}/{third_id}"))

show("8. GET: усі студенти", requests.get(BASE_URL))

show("9. DELETE: видалення першого студента", requests.delete(f"{BASE_URL}/{first_id}"))

show("10. GET: усі студенти (фінальний стан)", requests.get(BASE_URL))
