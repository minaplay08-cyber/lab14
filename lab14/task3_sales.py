import csv
import json

def process_sales():
    """Анализирует sales.csv, группирует данные и сохраняет статистику."""
    try:
        sales = []
        with open("sales.csv", "r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                qty, price = int(row["Количество"]), int(row["Цена"])
                sales.append({"Дата": row["Дата"], "Товар": row["Товар"], "Количество": qty, "Цена": price, "Выручка": qty * price})
        
        # Группировка по товарам
        prod_stats = {}
        for s in sales:
            prod_stats.setdefault(s["Товар"], {"total_qty": 0, "total_rev": 0})
            prod_stats[s["Товар"]]["total_qty"] += s["Количество"]
            prod_stats[s["Товар"]]["total_rev"] += s["Выручка"]
            
        # Группировка по дням
        day_stats = {}
        for s in sales:
            day_stats[s["Дата"]] = day_stats.get(s["Дата"], 0) + s["Выручка"]
            
        best_prod = max(prod_stats.items(), key=lambda x: x[1]["total_rev"])
        best_day = max(day_stats.items(), key=lambda x: x[1])
        
        summary = {
            "total_revenue": sum(s["Выручка"] for s in sales),
            "total_items_sold": sum(s["Количество"] for s in sales),
            "best_product": best_prod[0],
            "best_product_revenue": best_prod[1]["total_rev"],
            "best_day": best_day[0],
            "best_day_revenue": best_day[1]
        }
        with open("sales_summary.json", "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=4)
            
        prod_rows = [{"Товар": k, "Общее_количество": v["total_qty"], "Общая_выручка": v["total_rev"]} for k, v in prod_stats.items()]
        with open("sales_by_product.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["Товар", "Общее_количество", "Общая_выручка"])
            writer.writeheader()
            writer.writerows(prod_rows)
            
        print("✅ Задание 3 выполнено.")
    except Exception as e:
        print(f"❌ Ошибка в задании 3: {e}")

if __name__ == "__main__":
    process_sales()