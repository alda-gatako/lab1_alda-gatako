import csv
import os

FILE_NAME = "grades.csv"

def read_csv():
    if not os.path.exists(FILE_NAME):
        print("Error: grades.csv file not found.")
        return []

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    if len(data) == 0:
        print("Error: CSV file is empty.")
        return []

    return data


def validate_grades(data):
    for row in data:
        score = float(row["Score"])
        if score < 0 or score > 100:
            print(f"Invalid score detected: {score}")
            return False
    return True


def validate_weights(data):
    total_weight = 0
    formative = 0
    summative = 0

    for row in data:
        weight = float(row["Weight"])
        total_weight += weight

        if row["Category"].lower() == "formative":
            formative += weight
        elif row["Category"].lower() == "summative":
            summative += weight

    if total_weight != 100:
        print("Error: Total weight is not 100")
        return False

    if formative != 60:
        print("Error: Formative weight is not 60")
        return False

    if summative != 40:
        print("Error: Summative weight is not 40")
        return False

    return True


def calculate_results(data):
    total_grade = 0
    formative_score = 0
    formative_weight = 0
    summative_score = 0
    summative_weight = 0

    for row in data:
        score = float(row["Score"])
        weight = float(row["Weight"])
        category = row["Category"].lower()

        weighted = score * weight / 100
        total_grade += weighted

        if category == "formative":
            formative_score += weighted
            formative_weight += weight
        else:
            summative_score += weighted
            summative_weight += weight

    # Calculate percentages
    formative_percent = (formative_score / formative_weight) * 100
    summative_percent = (summative_score / summative_weight) * 100

    gpa = (total_grade / 100) * 5.0

    return total_grade, gpa, formative_percent, summative_percent


def pass_fail(formative, summative):
    if formative >= 50 and summative >= 50:
        return "PASSED"
    return "FAILED"


def resubmission(data):
    failed = []

    for row in data:
        if row["Category"].lower() == "formative":
            score = float(row["Score"])
            if score < 50:
                failed.append(row)

    if not failed:
        return []

    # find highest weight
    max_weight = max(float(row["Weight"]) for row in failed)

    resubmit = [row["Assignment"] for row in failed if float(row["Weight"]) == max_weight]

    return resubmit


def main():
    data = read_csv()
    if not data:
        return

    if not validate_grades(data):
        return

    if not validate_weights(data):
        return

    total, gpa, f_percent, s_percent = calculate_results(data)

    status = pass_fail(f_percent, s_percent)

    resubmit = resubmission(data)

    print("\n===== RESULTS =====")
    print(f"Total Grade: {total:.2f}")
    print(f"GPA: {gpa:.2f}")
    print(f"Formative %: {f_percent:.2f}")
    print(f"Summative %: {s_percent:.2f}")
    print(f"Status: {status}")

    if status == "FAILED":
        if resubmit:
            print("Resubmit:", ", ".join(resubmit))
        else:
            print("No resubmission needed")


if __name__ == "__main__":
    main()
