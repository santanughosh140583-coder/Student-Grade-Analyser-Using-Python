def get_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"


def check_status(marks_list):
    for m in marks_list:
        if m < 40:
            return "Fail"
    return "Pass"


def get_valid_float(prompt):
    while True:
        try:
            val = float(input(prompt))
            if 0 <= val <= 100:
                return val
            print("Invalid marks! Must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")


def input_student_data():
    while True:
        try:
            num_students = int(input("Enter number of students: "))
            if num_students > 0:
                break
            print("Number of students must be at least 1.")
        except ValueError:
            print("Invalid input! Please enter an integer.")

    while True:
        subjects_input = input("Enter subjects (comma-separated): ").strip()
        subjects = [s.strip() for s in subjects_input.split(",") if s.strip()]
        if subjects:
            break
        print("Please enter at least one subject name.")

    all_students = []

    for i in range(num_students):
        print(f"\nEntering details for Student {i + 1}:")
        name = input("Student Name: ").strip()
        if not name:
            name = f"Student_{i + 1}"

        marks = {}
        for sub in subjects:
            marks[sub] = get_valid_float(f"Marks for {sub} (0-100): ")

        all_students.append({"name": name, "marks": marks})

    return all_students, subjects


def analyze_performance(students, subjects):
    reports = []

    for s in students:
        name = s["name"]
        marks_dict = s["marks"]
        marks_values = list(marks_dict.values())

        total = sum(marks_values)
        avg = total / len(marks_values)
        status = check_status(marks_values)
        grade = get_grade(avg) if status == "Pass" else "F"

        best_subject = max(marks_dict, key=marks_dict.get)
        weakest_subject = min(marks_dict, key=marks_dict.get)

        reports.append({
            "name": name,
            "total": total,
            "average": avg,
            "grade": grade,
            "status": status,
            "best": best_subject,
            "weakest": weakest_subject,
        })

    total_class_avg = sum(r["average"] for r in reports) / len(reports)
    passed_count = sum(1 for r in reports if r["status"] == "Pass")
    pass_rate = (passed_count / len(reports)) * 100

    subject_averages = {}
    for sub in subjects:
        scores = [s["marks"][sub] for s in students]
        subject_averages[sub] = sum(scores) / len(scores)

    hardest_subject = min(subject_averages, key=subject_averages.get)

    return reports, total_class_avg, pass_rate, hardest_subject, subject_averages


def display_reports(reports, class_avg, pass_rate, hardest_sub, subject_averages):
    print("\n" + "=" * 75)
    print(f"{'STUDENT ACADEMIC PERFORMANCE REPORT':^75}")
    print("=" * 75)
    print(f"{'Name':<15} | {'Total':<8} | {'Average':<8} | {'Grade':<6} | {'Status':<6} | {'Strength':<12} | {'Weakness'}")
    print("-" * 75)

    for r in reports:
        print(f"{r['name']:<15} | {r['total']:<8.2f} | {r['average']:<8.2f} | {r['grade']:<6} | {r['status']:<6} | {r['best']:<12} | {r['weakest']}")

    print("=" * 75)
    print(f"Class Average        : {class_avg:.2f}")
    print(f"Overall Pass Rate    : {pass_rate:.1f}%")
    print(f"Hardest Subject      : {hardest_sub} (Avg: {subject_averages[hardest_sub]:.2f})")
    print("-" * 75)
    print("Subject-wise Averages:")
    for sub, avg in subject_averages.items():
        print(f"  - {sub:<15}: {avg:.2f}")
    print("=" * 75)


def main():
    students, subjects = input_student_data()
    reports, class_avg, pass_rate, hardest_sub, sub_averages = analyze_performance(students, subjects)
    display_reports(reports, class_avg, pass_rate, hardest_sub, sub_averages)


if __name__ == "__main__":
    main()