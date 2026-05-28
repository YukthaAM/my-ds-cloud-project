import csv

def load_data(filepath):
    students = []
    with open(filepath, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            students.append(row)
    return students

def calculate_average(student):
    scores = [int(student['Math']),
              int(student['Science']),
              int(student['English'])]
    return sum(scores) / len(scores)

def main():
    students = load_data('data/marks.csv')
    print("=== Student Marks Report ===\n")
    for s in students:
        avg = calculate_average(s)
        print(f"{s['Name']}: Average = {avg:.1f}")

    top = max(students, key=calculate_average)
    print(f"\nTop scorer: {top['Name']} "
          f"({calculate_average(top):.1f})")

if __name__ == "__main__":
    main()