student = {"имя": "Аркадий", "возраст": 22, "город": "Рига", "группа": "ИВТ-101"}
print(student)



student = {"имя": "Аркадий", "возраст": 22, "город": "Рига"}
print(f"Имя: {student['имя']}")
print(f"Возраст: {student['возраст']}")



student = {"имя": "Аркадий", "возраст": 22, "город": "Рига"}
student["возраст"] = 23
print(student)



student = {"имя": "Аркадий", "возраст": 22}
student["факультет"] = "Информационных технологий"
print(student)



student = {"имя": "Аркадий", "возраст": 22, "город": "Рига"}
del student["город"]
print(student)



student = {"имя": "Аркадий", "возраст": 22, "город": "Рига"}
key = input("Введите ключ: ")
result = key in student
print(result)



student = {"имя": "Аркадий", "возраст": 22, "город": "Рига"}

print("Ключи:")
for key in student:
    print(key)

print("Значения:")
for value in student.values():
    print(value)

print("Пары:")
for key, value in student.items():
    print(f"{key}: {value}")



dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict1.update(dict2)
print(dict1)



student = {"имя": "Аркадий", "возраст": 22}
key = input("Введите ключ: ")
value = student.get(key, "Ключ не найден")
print(value)



scores = {"математика": 90, "физика": 85, "информатика": 95}
total = sum(scores.values())
print(f"Сумма всех оценок: {total}")



