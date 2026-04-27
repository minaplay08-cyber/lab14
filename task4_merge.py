import csv
import json

def merge_students_grades():
    """Объединяет students.csv и grades.json, считает средний балл и статусы."""
    try:
        with open("students.csv", "r", encoding="utf-8") as f:
            students = {int(r["student_id"]): {"student_id": int(r["student_id"]), "name": r["name"], "group": r["group"], "grades": []} for r in csv.DictReader(f)}
            
        with open("grades.json", "r", encoding="utf-8") as f:
            grades = json.load(f)
            
        for g in grades:
            if g["student_id"] in students:
                students[g["student_id"]]["grades"].append({"subject": g["subject"], "grade": g["grade"]})
                
        group_subject_avgs = {}
        for s in students.values():
            if s["grades"]:
                avg = sum(g["grade"] for g in s["grades"]) / len(s["grades"])
                s["average"] = round(avg, 2)
                s["status"] = "отличник" if avg >= 4.5 else "хорошист" if avg >= 3.5 else "троечник"
                
                for g in s["grades"]:
                    key = f"{s['group']}_{g['subject']}"
                    group_subject_avgs.setdefault(key, {"group": s["group"], "subject": g["subject"], "sum": 0, "count": 0})
                    group_subject_avgs[key]["sum"] += g["grade"]
                    group_subject_avgs[key]["count"] += 1
            else:
                s["average"] = 0.0
                s["status"] = "нет оценок"
                
        final_avgs = {k: round(v["sum"]/v["count"], 2) for k, v in group_subject_avgs.items()}
        
        report = {"students": list(students.values()), "group_subject_averages": final_avgs}
        with open("students_full_report.json", "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=4)
        print("✅ Задание 4 выполнено.")
    except Exception as e:
        print(f"❌ Ошибка в задании 4: {e}")

if __name__ == "__main__":
    merge_students_grades()