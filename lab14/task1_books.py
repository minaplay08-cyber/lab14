import csv
import json

def process_books():
    """Читает books.csv, добавляет вычисляемые поля и сохраняет в JSON."""
    books = []
    try:
        with open("books.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                price = int(row["Цена"])
                year = int(row["Год"])
                
                discount = round(price * 0.1, 2)
                final_price = round(price - discount, 2)
                century = (year - 1) // 100 + 1  # Корректный расчет века
                
                books.append({
                    "Название": row["Название"],
                    "Автор": row["Автор"],
                    "Год": year,
                    "Жанр": row["Жанр"],
                    "Цена": price,
                    "Скидка": discount,
                    "Цена_со_скидкой": final_price,
                    "Век": century
                })
        with open("books_discount.json", "w", encoding="utf-8") as f:
            json.dump(books, f, ensure_ascii=False, indent=4)
        print("✅ Задание 1 выполнено. Файл 'books_discount.json' сохранен.")
    except Exception as e:
        print(f"❌ Ошибка в задании 1: {e}")

if __name__ == "__main__":
    process_books()