#Задание 1

import sqlite3

con = sqlite3.connect("books.db")
cur = con.cursor()
cur.execute("PRAGMA foreign_keys = ON")

cur.executescript("""
CREATE TABLE IF NOT EXISTS Authors (
    id          INTEGER PRIMARY KEY,
    first_name  VARCHAR(50),
    last_name   VARCHAR(50),
    birth_year  INT,
    death_year  INT,
    bio         TEXT
);

CREATE TABLE IF NOT EXISTS Books (
    id             INTEGER PRIMARY KEY,
    title          VARCHAR(255),
    published_date INT,
    author_id      BIGINT,
    FOREIGN KEY (author_id) REFERENCES Authors(id)
);

INSERT OR IGNORE INTO Authors VALUES (1, "Федор", "Достоевский", 1821, 1881, "Фёдор Михайлович Достоевский — русский писатель, философ, публицист, мыслитель и журналист.");
INSERT OR IGNORE INTO Authors VALUES (2, "Михаил", "Булгаков", 1888, 1911, "Михаил Афанасьевич Булгаков — русский писатель, драматург, театральный режиссёр.");
INSERT OR IGNORE INTO Authors VALUES (3, "Эдгар", "Аллан По", NULL, 1911, "Эдгар Аллан По — американский писатель, поэт, литературный критик.");
INSERT OR IGNORE INTO Authors VALUES (4, "Николай", "Гоголь", 1812, 1852, "Николай Васильевич Гоголь — русский писатель, драматург, театральный режиссёр.");
INSERT OR IGNORE INTO Authors VALUES (5, "Агата", "Кристи", 1853, 1890, "Агата Кристи — английская писательница, известная своими детективами.");

INSERT OR IGNORE INTO Books VALUES (1, "Преступление и наказание", 1866, 1);
INSERT OR IGNORE INTO Books VALUES (2, "Идиот", 1869, 1);
INSERT OR IGNORE INTO Books VALUES (3, "Мастер и Маргарита", 1967, 2);
INSERT OR IGNORE INTO Books VALUES (4, "Роковые яйца", 1925, 2);
INSERT OR IGNORE INTO Books VALUES (5, "Ворон", 1845, 3);
INSERT OR IGNORE INTO Books VALUES (6, "Падение дома Ашеров", 1839, 3);
INSERT OR IGNORE INTO Books VALUES (7, "Мертвые души", 1842, 4);
INSERT OR IGNORE INTO Books VALUES (8, "Тарас Бульба", 1835, 4);
INSERT OR IGNORE INTO Books VALUES (9, "Убийство в Восточном экспрессе", 1934, 5);
INSERT OR IGNORE INTO Books VALUES (10, "Смерть на Ниле", 1937, 5);
""")

con.commit()
con.close()

#Задание 2

def show_books():
    con = sqlite3.connect("books.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM Books")
    books = cur.fetchall()
    for book in books:
        print(book)
    con.close()

def show_authors():
    con = sqlite3.connect("books.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM Authors")
    authors = cur.fetchall()
    for author in authors:
        print(author)
    con.close()

show_books()
show_authors()

#Задание 3

def add_book():
    print("Введите данные для новой книги:")
    book_id = input("ID книги: ")
    title = input("Название книги: ")
    published_date = input("Год публикации: ")
    author_id = input("ID автора: ")    
    
    con = sqlite3.connect("books.db")
    cur = con.cursor()

    try:
        cur.execute("INSERT INTO Books VALUES (?, ?, ?, ?)", (book_id, title, published_date, author_id))
        con.commit()
        print("Книга успешно добавлена.")
    except sqlite3.IntegrityError as e:
        print(f"Ошибка при добавлении книги: {e}")
    finally:
        con.close()

def add_author():
    print("Введите данные для нового автора:")
    id = input("ID автора: ")
    first_name = input("Имя автора: ")
    last_name = input("Фамилия автора: ")
    birth_year = input("Год рождения: ")
    death_year = input("Год смерти: ")
    bio = input("Биография автора: ")
    
    con = sqlite3.connect("books.db")
    cur = con.cursor()

    try:
        cur.execute("INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?)", (id, first_name, last_name, birth_year, death_year, bio))
        con.commit()
        print("Автор успешно добавлен.")
    except sqlite3.IntegrityError as e:
        print(f"Ошибка при добавлении автора: {e}")
    finally:
        con.close()

add_book()
add_author()

#Задание 4

def main_menu():
    while True:
        print("\nМеню:")
        print("1. Показать все книги")
        print("2. Показать всех авторов")
        print("3. Добавить книгу")
        print("4. Добавить автора")
        print("5. Выйти")

        choice = input("Выберите действие (1-5): ")

        if choice == '1':
            show_books()
        elif choice == '2':
            show_authors()
        elif choice == '3':
            add_book()
        elif choice == '4':
            add_author()
        elif choice == '5':
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите действие от 1 до 5.")

main_menu()

