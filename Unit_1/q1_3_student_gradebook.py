# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics

SUBJECTS = ("Mathematics", "Python", "Data Structures", "DBMS")
PASS_MARK = 40.0


def assign_grade(percentage: float, passed_all: bool) -> str:
    """Assign letter grade (A/B/C/D/F) based on percentage and pass status."""
    if not passed_all or percentage < 40.0:
        return "F"
    elif percentage >= 85.0:
        return "A"
    elif percentage >= 70.0:
        return "B"
    elif percentage >= 55.0:
        return "C"
    else:
        return "D"


def read_mark(subject_name: str) -> float:
    """Read and validate a subject mark in the range [0, 100]."""
    while True:
        try:
            score = float(input(f"    Enter marks for {subject_name} (0-100): ").strip())
            if 0.0 <= score <= 100.0:
                return score
            print("    [Invalid] Marks must be between 0 and 100.")
        except ValueError:
            print("    [Invalid] Please enter a valid numeric mark.")


def collect_gradebook() -> tuple:
    """Accept details for N students and return an immutable nested tuple."""
    while True:
        try:
            n = int(input("Enter number of students (N): ").strip())
            if n > 0:
                break
            print("  [Invalid] N must be at least 1.")
        except ValueError:
            print("  [Invalid] Please enter an integer for N.")

    gradebook = ()
    for idx in range(1, n + 1):
        print(f"\n--- Student {idx} of {n} ---")
        roll_no = input("  Roll Number: ").strip() or f"S{idx:02d}"
        name = input("  Name       : ").strip() or f"Student_{idx}"
        m1 = read_mark(SUBJECTS[0])
        m2 = read_mark(SUBJECTS[1])
        m3 = read_mark(SUBJECTS[2])
        m4 = read_mark(SUBJECTS[3])

        # Tuple packing into nested immutable record: (roll_no, name, (m1, m2, m3, m4))
        student_record = (roll_no, name, (m1, m2, m3, m4))
        gradebook = gradebook + (student_record,)

    return gradebook


def analyze_gradebook(gradebook: tuple) -> None:
    """Analyze nested student tuples using tuple unpacking and nested loops."""
    num_students = len(gradebook)
    num_subjects = len(SUBJECTS)
    subject_totals = [0.0] * num_subjects
    passed_all_count = 0
    evaluated_records = ()

    print("\n" + "=" * 78)
    print("                     IMMUTABLE STUDENT GRADEBOOK REPORT")
    print("=" * 78)
    print(f"{'Roll No':<12} {'Name':<18} {'Marks (4 Subj)':<22} {'Total':>7} {'Percent':>8} {'Grade':>6}")
    print("-" * 78)

    for roll_no, name, marks in gradebook:  # Tuple unpacking
        m1, m2, m3, m4 = marks              # Nested tuple unpacking
        total = 0.0
        passed_all = True

        for subj_idx in range(num_subjects):  # Nested loop over subjects
            score = marks[subj_idx]
            total += score
            subject_totals[subj_idx] += score
            if score < PASS_MARK:
                passed_all = False

        if passed_all:
            passed_all_count += 1

        percentage = total / num_subjects
        grade = assign_grade(percentage, passed_all)
        marks_str = f"{m1:.0f}, {m2:.0f}, {m3:.0f}, {m4:.0f}"

        print(f"{roll_no:<12} {name:<18} {marks_str:<22} {total:>7.1f} {percentage:>7.2f}% {grade:>6}")
        evaluated_records = evaluated_records + ((roll_no, name, total, percentage, grade),)

    print("-" * 78)

    # Sort records descending by percentage to identify topper, lowest scorer, and ranked tuple
    sorted_by_pct = tuple(sorted(evaluated_records, key=lambda rec: rec[3], reverse=True))
    topper_roll, topper_name, topper_total, topper_pct, topper_grade = sorted_by_pct[0]
    low_roll, low_name, low_total, low_pct, low_grade = sorted_by_pct[-1]
    ranked_names = tuple(name for _, name, _, _, _ in sorted_by_pct)

    print("\nClass Analytics Summary:")
    print(f"  Class Topper                : {topper_name} ({topper_roll}) - {topper_pct:.2f}% [Grade {topper_grade}]")
    print(f"  Lowest Scorer               : {low_name} ({low_roll}) - {low_pct:.2f}% [Grade {low_grade}]")
    print(f"  Students Passing All Subjs  : {passed_all_count} / {num_students}")

    print("\nSubject-Wise Averages:")
    for idx, subj in enumerate(SUBJECTS):
        avg = subject_totals[idx] / num_students
        print(f"  {subj:<18}: {avg:>6.2f}")

    print("\nRanked Tuple of Student Names (High -> Low):")
    print(f"  {ranked_names}")
    for rank, (_, s_name, _, s_pct, s_grade) in enumerate(sorted_by_pct, start=1):
        print(f"  #{rank}. {s_name:<18} ({s_pct:.2f}%, Grade {s_grade})")
    print("=" * 78)


def main() -> None:
    print("=== IMMUTABLE STUDENT GRADEBOOK ANALYTICS (Q1.3) ===")
    gradebook = collect_gradebook()
    analyze_gradebook(gradebook)


if __name__ == "__main__":
    main()
