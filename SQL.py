import sqlite3
from tabulate import tabulate

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        grade INTEGER,
        city TEXT
    )
''')

cursor.execute('DELETE FROM Students')

students = [
    ('Анвар', 18, 5, 'Москва'),
    ('Вероника', 19, 4, 'Казань'),
    ('Сергей', 20, 5, 'Самара'),
    ('Володя', 18, 3, 'Омск'),
    ('Вика', 21, 4, 'Тула'),
    ('Павел', 22, 5, 'Пермь'),
    ('Юлия', 20, 3, 'Томск'),
    ('Андрей', 19, 4, 'Сочи'),
    ('Виктор', 18, 5, 'Уфа'),
    ('Светлана', 21, 4, 'Воронеж')
]

cursor.executemany('INSERT INTO Students (name, age, grade, city) VALUES (?, ?, ?, ?)', students)
conn.commit()

def print_pretty(title, data, headers):
    print(f"\n{title}")
    print(tabulate(data, headers=headers, tablefmt="grid", numalign="center", stralign="center"))

cursor.execute('SELECT * FROM Students')
all_students = cursor.fetchall()
print_pretty("📋 ПОЛНЫЙ СПИСОК СТУДЕНТОВ", all_students, ["ID", "Имя", "Возраст", "Оценка", "Город"])

cursor.execute('SELECT name, age, grade, city FROM Students WHERE grade = 5')
grade_5 = cursor.fetchall()
print_pretty("⭐ СТУДЕНТЫ С ОЦЕНКОЙ 5", grade_5, ["Имя", "Возраст", "Оценка", "Город"])

cursor.execute('SELECT name, age, grade, city FROM Students WHERE grade = 4')
grade_4 = cursor.fetchall()
print_pretty("👍 СТУДЕНТЫ С ОЦЕНКОЙ 4", grade_4, ["Имя", "Возраст", "Оценка", "Город"])

cursor.execute('SELECT name, age, grade, city FROM Students WHERE grade = 3')
grade_3 = cursor.fetchall()
print_pretty("👎 СТУДЕНТЫ С ОЦЕНКОЙ 3", grade_3, ["Имя", "Возраст", "Оценка", "Город"])

cursor.execute('SELECT * FROM Students WHERE city = "Москва"')
moscow_student = cursor.fetchall()
print_pretty("СТУДЕНТ ИЗ МОСКВЫ", moscow_student, ["ID", "Имя", "Возраст", "Оценка", "Город"])


conn.close() cd /d "%USERPROFILE%\Desktop"