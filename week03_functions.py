# Function to calculate the average of three numbers
def calculate_average(g1, g2, g3):
    return (g1 + g2 + g3) / 3

# Function to determine the remark based on the average
def get_remark(average):
    if average >= 90 and average <= 100:
        return "Excellent"
    elif average >= 85:
        return "Very Good"
    elif average >= 80:
        return "Good"
    elif average >= 75:
        return "Fair"
    else:
        return "Failed"

# --- Main Program Execution ---
print("--- Student Grade Processor ---")
# 1. Input
name = input("Enter Student Name: ")
s1 = float(input("Enter Grade 1: "))
s2 = float(input("Enter Grade 2: "))
s3 = float(input("Enter Grade 3: "))

# 2. Process (Using Functions)
avg = calculate_average(s1, s2, s3)
remark = get_remark(avg)

# 3. Output
print("-" * 30)
print(f"Student: {name}")
print(f"Average: {avg:.2f}")
print(f"Remark:  {remark}")
print("-" * 30)