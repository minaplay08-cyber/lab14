import csv
import json
from datetime import datetime

def generate_report():
    """Генерирует читаемый текстовый отчет на основе статистики продаж."""
    try:
        with open("sales_summary.json", "r", encoding="utf-8") as f:
            summary = json.load(f)
        with open("sales_by_product.csv", "r", encoding="utf-8") as f:
            products = list(csv.DictReader(f))
            
        total_rev = summary["total_revenue"]
        sorted_prods = sorted(products, key=lambda x: int(x["Общая_выручка"]), reverse=True)
        
        lines = [
            "=" * 40,
            "ОТЧЕТ ПО ДАННЫМ",
            "=" * 40,
            f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Количество записей: {len(products)}",
            f"Общая выручка: {total_rev:,} руб.\n",
            "ТОП ПО ВЫРУЧКЕ:"
        ]
        for i, p in enumerate(sorted_prods, 1):
            pct = (int(p["Общая_выручка"]) / total_rev) * 100
            lines.append(f"{i}. {p['Товар']} - {int(p['Общая_выручка']):,} руб. ({pct:.1f}%)")
            
        lines.append("\nГРУППИРОВКА ПО ТОВАРАМ:")
        for p in sorted_prods:
            pct = (int(p["Общая_выручка"]) / total_rev) * 100
            lines.append(f"{p['Товар']}: {int(p['Общая_выручка']):,} руб. ({pct:.1f}%)")
        lines.append("=" * 40)
        
        report_text = "\n".join(lines)
        with open("sales_report.txt", "w", encoding="utf-8") as f:
            f.write(report_text)
        print(report_text)
        print("\n✅ Задание 6 выполнено. Отчет сохранен в 'sales_report.txt'")
    except Exception as e:
        print(f"❌ Ошибка в задании 6: {e}")

if __name__ == "__main__":
    generate_report()