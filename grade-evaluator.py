import csv

filename = "grades.csv"

try:
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)

        total_grade = 0
        total_weight = 0
        formative_total = 0
        summative_total = 0

        formative_weight = 0
        summative_weight = 0

        failed_formative = []
        highest_weight = 0

        for row in reader:
            assignment = row['Assignment']
            category = row['Category']
            score = float(row['Score'])
            weight = float(row['Weight'])

            # Grade validation
            if score < 0 or score > 100:
                print("Invalid score detected:", assignment)
                continue

            weighted_score = (score * weight) / 100
            total_grade += weighted_score
            total_weight += weight

            if category == "Formative":
                formative_total += weighted_score
                formative_weight += weight

                if score < 50:
                    if weight > highest_weight:
                        highest_weight = weight
                        failed_formative = [assignment]
                    elif weight == highest_weight:
                        failed_formative.append(assignment)

            elif category == "Summative":
                summative_total += weighted_score
                summative_weight += weight

        # Weight validation
        if total_weight != 100:
            print("Error: Total weight must equal 100")

        if formative_weight != 60:
            print("Error: Formative weight must equal 60")

        if summative_weight != 40:
            print("Error: Summative weight must equal 40")

        # GPA Calculation
        gpa = (total_grade / 100) * 5.0

        print("Final Grade:", total_grade)
        print("GPA:", round(gpa,2))

        # Pass/Fail decision
        if formative_total >= 30 and summative_total >= 20:
            print("FINAL STATUS: PASSED")
        else:
            print("FINAL STATUS: FAILED")

            if failed_formative:
                print("Resubmit the following assignments:")
                for a in failed_formative:
                    print("-", a)

except FileNotFoundError:
    print("Error: grades.csv file not found.")