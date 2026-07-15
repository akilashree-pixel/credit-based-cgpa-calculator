print(" CGPA Calculator ")
n = int(input("Enter the number of subjects: "))

total_credit = 0
total_credit_points = 0

for i in range(1, n + 1):
    print(f"\nSubject {i}")

    credit = float(input("Enter Credit: "))
    grade_point = int(input("Enter Grade Point (10/9/8/7/6/5/0): "))

    total_credit += credit
    total_credit_points += credit * grade_point

cgpa = total_credit_points / total_credit

print("\nRESULT ")
print("Total Credits :", total_credit)
print("Total Credit Points :", total_credit_points)
print("CGPA :", round(cgpa, 2))