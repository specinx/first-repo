import csv
import os
import threading
from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False  

CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.csv")
FIELDNAMES = ["id", "first_name", "last_name", "age"]
EDITABLE_FIELDS = {"first_name", "last_name", "age"}

lock = threading.Lock()

def read_students():
    if not os.path.exists(CSV_FILE):
        write_students([])
        return []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        students = []
        for row in csv.DictReader(f):
            row["id"] = int(row["id"])
            row["age"] = int(row["age"])
            students.append(row)
        return students

def write_students(students):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(students)

def next_id(students):
    return max((s["id"] for s in students), default=0) + 1

def error(message, code=400):
    return jsonify({"error": message}), code

def validate_body(data, required):
    if not isinstance(data, dict) or not data:
        return None, error("Тіло запиту порожнє або не є JSON-обʼєктом")

    unknown = set(data) - EDITABLE_FIELDS
    if unknown:
        return None, error(f"Неіснуючі поля: {', '.join(sorted(unknown))}")

    not_allowed = set(data) - required
    if not_allowed:
        return None, error(f"Поля не дозволені для цього запиту: {', '.join(sorted(not_allowed))}")

    missing = required - set(data)
    if missing:
        return None, error(f"Відсутні обовʼязкові поля: {', '.join(sorted(missing))}")

    clean = {}
    for key, value in data.items():
        if key == "age":
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                return None, error("Поле 'age' має бути невідʼємним цілим числом")
            clean[key] = value
        else:
            if not isinstance(value, str) or not value.strip():
                return None, error(f"Поле '{key}' має бути непорожнім рядком")
            clean[key] = value.strip()
    return clean, None


# ---------- GET ----------
@app.get("/students")
def get_students():
    with lock:
        students = read_students()
    last_name = request.args.get("last_name")
    if last_name is not None:
        found = [s for s in students if s["last_name"] == last_name]
        if not found:
            return error(f"Студентів з прізвищем '{last_name}' не знайдено", 404)
        return jsonify(found), 200
    return jsonify(students), 200


@app.get("/students/<int:student_id>")
def get_student_by_id(student_id):
    with lock:
        students = read_students()
    for s in students:
        if s["id"] == student_id:
            return jsonify(s), 200
    return error(f"Студента з ID {student_id} не знайдено", 404)


@app.get("/students/last_name/<last_name>")
def get_student_by_last_name(last_name):
    with lock:
        students = read_students()
    found = [s for s in students if s["last_name"] == last_name]
    if not found:
        return error(f"Студентів з прізвищем '{last_name}' не знайдено", 404)
    return jsonify(found), 200


# ---------- POST ----------
@app.post("/students")
def create_student():
    data = request.get_json(silent=True)
    clean, err = validate_body(data, {"first_name", "last_name", "age"})
    if err:
        return err 

    with lock:
        students = read_students()
        student = {"id": next_id(students), **clean}
        students.append(student)
        write_students(students)
    return jsonify(student), 201


# ---------- PUT ----------
@app.put("/students/<int:student_id>")
def update_student(student_id):
    data = request.get_json(silent=True)
    with lock:
        students = read_students()
        student = next((s for s in students if s["id"] == student_id), None)
        if student is None:
            return error(f"Студента з ID {student_id} не знайдено", 404)

        clean, err = validate_body(data, {"first_name", "last_name", "age"})
        if err:
            return err

        student.update(clean)
        write_students(students)
    return jsonify(student), 200


# ---------- PATCH ----------
@app.patch("/students/<int:student_id>")
def patch_student(student_id):
    data = request.get_json(silent=True)
    with lock:
        students = read_students()
        student = next((s for s in students if s["id"] == student_id), None)
        if student is None:
            return error(f"Студента з ID {student_id} не знайдено", 404)

        clean, err = validate_body(data, {"age"})
        if err:
            return err

        student["age"] = clean["age"]
        write_students(students)
    return jsonify(student), 200


# ---------- DELETE ----------
@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    with lock:
        students = read_students()
        remaining = [s for s in students if s["id"] != student_id]
        if len(remaining) == len(students):
            return error(f"Студента з ID {student_id} не знайдено", 404)
        write_students(remaining)
    return jsonify({"message": f"Студента з ID {student_id} успішно видалено"}), 200


if __name__ == "__main__":
    app.run(debug=True)
