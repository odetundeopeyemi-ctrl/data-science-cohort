import csv
import statistics
import sys

def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def read_students(filename):
    students = []

    with open(filename) as file:
      reader = csv.DictReader(file)
      for row in reader:
        try:
          score = float(row["score"])
          students.append({"name": row["name"],
                         "course": row["course"],
                         "score": score,
                         "grade": letter(score)})
        except ValueError:
            print(f'Skipping {row["name"]}: score "{row["score"]}" is not a number')
    return students



def write_report(students):
  students.sort(key=lambda s: s["score"], reverse=True)

  with open("report.txt", "w") as file:
    for student in students:
        file.write(f'{student["name"]}, {int(student["score"])}, {student["grade"]}\n')
  print("Report saved to report.txt")

def main():
    if len(sys.argv) != 2:
        print("Usage: python gradebook.py students.csv")
        return

    filename = sys.argv[1]
    students = read_students(filename)

    scores = [student["score"] for student in students]

    mean_score = statistics.mean(scores)
    median_score = statistics.median(scores)

    highest = max(students, key=lambda s: s["score"])
    lowest = min(students, key=lambda s: s["score"])

    print(f'Students:{len(students)}')
    print(f'Mean:{mean_score}')
    print(f'Median:{median_score}')
    print(f'Highest:{highest["name"]}({highest["score"]})')
    print(f'Lowest:{lowest["name"]}({lowest["score"]})')
    write_report(students)

if __name__ == "__main__":
    main()
