import sqlite3

# Подключаемся к базе данных (файл создастся автоматически)
conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

# Создаем таблицу
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")

# Добавляем данные
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Alice", 30))
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Bob", 25))
conn.commit()
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

print("Пользователи в базе данных:")
for row in rows:
    print(f"ID: {row[0]}, Имя: {row[1]}, Возраст: {row[2]}")
conn.close()

print("\nБаза данных создана! Файл: my_database.db")
