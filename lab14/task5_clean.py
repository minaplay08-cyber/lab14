import csv
import json
import re

def clean_data():
    """Очищает грязные данные, валидирует поля и сохраняет результат."""
    def clean_phone(phone):
        digits = re.sub(r'\D', '', phone)
        if digits.startswith('8') and len(digits) == 11: digits = '7' + digits[1:]
        return f"+7-{digits[1:4]}-{digits[4:7]}-{digits[7:9]}-{digits[9:11]}" if len(digits) == 11 and digits.startswith('7') else None

    def clean_email(email):
        email = email.strip()
        parts = email.split('@')
        return email if len(parts) == 2 and '.' in parts[1] else None

    def clean_age(age_str):
        digits = re.sub(r'\D', '', age_str)
        return int(digits) if digits else None

    cleaned = []
    try:
        with open("dirty_data.csv", "r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                name = row["Имя"].strip().title()
                phone = clean_phone(row["Телефон"])
                email = clean_email(row["Email"])
                age = clean_age(row["Возраст"])
                if phone and email and age:
                    cleaned.append({"Имя": name, "Телефон": phone, "Email": email, "Возраст": age, "Валидный": True})
                    
        with open("clean_data.csv", "w", encoding="utf-8", newline="") as f:
            csv.DictWriter(f, fieldnames=["Имя", "Телефон", "Email", "Возраст", "Валидный"]).writeheader()
            csv.DictWriter(f, fieldnames=["Имя", "Телефон", "Email", "Возраст", "Валидный"]).writerows(cleaned)
        with open("clean_data.json", "w", encoding="utf-8") as f:
            json.dump(cleaned, f, ensure_ascii=False, indent=4)
        print(f"✅ Задание 5 выполнено. Очищено и сохранено {len(cleaned)} записей.")
    except Exception as e:
        print(f"❌ Ошибка в задании 5: {e}")

if __name__ == "__main__":
    clean_data()