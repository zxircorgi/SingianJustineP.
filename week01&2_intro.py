# Student Grade Analyzer

# 1. Get User Input
name = input("Enter Student Name: ")
grade1 = float(input("Enter Grade for Subject 1: "))
grade2 = float(input("Enter Grade for Subject 2: "))
grade3 = float(input("Enter Grade for Subject 3: "))

# 2. Compute the Average
average = (grade1 + grade2 + grade3) / 3

# 3. Determine Remark using Logic
if average >= 90 and average <= 100:
    remark = "Excellent"
elif average >= 85:
    remark = "Very Good"
elif average >= 80:
    remark = "Good"
elif average >= 75:
    remark = "Fair"
else:
    remark = "Failed"

# 4. Display Results
print("\n" + "="*20)
print(f"STUDENT: {name}")
print(f"AVERAGE: {average:.2f}")
print(f"REMARK:  {remark}")
print("="*20)