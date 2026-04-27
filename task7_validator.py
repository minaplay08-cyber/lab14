import csv

def validate_csv_before_convert(filename):
    """Проверяет CSV файл на структурные ошибки перед конвертацией."""
    result = {"file_exists": False, "has_headers": False, "empty_lines": 0, "inconsistent_rows": 0, "missing_values": 0, "can_convert": True, "details": []}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.readlines()
        result["file_exists"] = True
        result["details"].append("✅ Файл найден")
        
        if not content:
            result["details"].append("❌ Файл пуст")
            result["can_convert"] = False
            return result
            
        headers = content[0].strip().split(",")
        result["has_headers"] = True
        result["details"].append(f"✅ Заголовки найдены: {len(headers)} полей")
        
        header_count = len(headers)
        for i, line in enumerate(content[1:], 2):
            if not line.strip():
                result["empty_lines"] += 1
                continue
            fields = line.strip().split(",")
            if len(fields) != header_count:
                result["inconsistent_rows"] += 1
                result["details"].append(f"❌ Ошибка в строке {i}: не хватает полей")
            if "" in fields:
                result["missing_values"] += 1
                
        if result["empty_lines"] > 0:
            result["details"].append(f"⚠ Пустых строк: {result['empty_lines']}")
            result["can_convert"] = False
        if result["inconsistent_rows"] > 0:
            result["can_convert"] = False
        if result["missing_values"] > 0:
            result["details"].append(f"⚠ Пропущенных значений: {result['missing_values']}")
        if result["can_convert"]:
            result["details"].append("✅ Ошибок в данных: 0. Можно конвертировать")
        else:
            result["details"].append("❌ Можно конвертировать? Нет (есть структурные ошибки)")
    except FileNotFoundError:
        result["details"].append("❌ Файл не найден")
        result["can_convert"] = False
        
    for d in result["details"]:
        print(d)
    return result

if __name__ == "__main__":
    print("Проверка файла 'students.csv':")
    validate_csv_before_convert("students.csv")
    print("\nПроверка файла 'dirty_data.csv':")
    validate_csv_before_convert("dirty_data.csv")