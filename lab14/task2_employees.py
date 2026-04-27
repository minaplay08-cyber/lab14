import csv
import json

def process_employees():
    """Обрабатывает employees.json, считает зарплату, фильтрует и сохраняет в CSV."""
    try:
        with open("employees.json", "r", encoding="utf-8") as f:
            emps = json.load(f)
            
        processed = []
        for e in emps:
            salary = e["hours"] * e["rate"]
            bonus_rate = 0.05 if e["department"] == "Sales" else 0.10
            bonus = round(salary * bonus_rate, 2)
            total = round(salary + bonus, 2)
            
            if total > 30000:
                processed.append({
                    "name": e["name"], "hours": e["hours"], "rate": e["rate"],
                    "department": e["department"], "salary": salary,
                    "bonus": bonus, "total_salary": total
                })
                
        processed.sort(key=lambda x: x["total_salary"], reverse=True)
        
        with open("employees_filtered.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "hours", "rate", "department", "salary", "bonus", "total_salary"])
            writer.writeheader()
            writer.writerows(processed)
        print("✅ Задание 2 выполнено. Файл 'employees_filtered.csv' сохранен.")
    except Exception as e:
        print(f"❌ Ошибка в задании 2: {e}")

if __name__ == "__main__":
    process_employees()