# exercise 3
def calculate_average(scores_list):
    total = 0
    for score in scores_list:
        total += score
    average = total / len(scores_list)
    return average

# Function to get letter grade
def get_grade(average):
    if average >= 90:
        grade = "A"
        remark = "Excellent"
    elif average >= 80:
        grade = "B"
        remark = "Good"
    elif average >= 70:
        grade = "C"
        remark = "Average"
    elif average >= 60:
        grade = "D"
        remark = "Below Average"
    else:
        grade = "F"
        remark = "Fail"
    
    return grade, remark

# Function to rank students
def rank_students(student_data):
    # Calculate averages and grades for each student
    ranked_list = []
    
    for name, scores in student_data:
        avg = calculate_average(scores)
        grade, remark = get_grade(avg)
        ranked_list.append((name, avg, grade, remark))
    
    # Sort using nested loops (no built-in sort)
    n = len(ranked_list)
    for i in range(n):
        for j in range(i + 1, n):
            if ranked_list[i][1] < ranked_list[j][1]:
                ranked_list[i], ranked_list[j] = ranked_list[j], ranked_list[i]
    
    return ranked_list

# Test data
students = [
    ("Alice", [85, 90, 88, 92]),
    ("Bob", [70, 75, 72, 68]),
    ("Charlie", [95, 98, 96, 97]),
    ("Diana", [60, 65, 62, 58]),
    ("Eve", [88, 85, 90, 87])
]

print("Exercise 3: Student Performance Ranking System")
print()
print("=" * 60)
print("POSITION | NAME     | AVERAGE | GRADE | REMARK")
print("=" * 60)

ranked = rank_students(students)

for position, student in enumerate(ranked, 1):
    name, avg, grade, remark = student
    print(f"{position:8} | {name:8} | {avg:7.2f} | {grade:5} | {remark}")

print("=" * 60)


#exercise one

def encrypt_name(full_name, key):
    encrypted = ""
    
    for char in full_name:
        if char.isupper():
            shifted = (ord(char) - ord('A') + key) % 26 + ord('A')
            encrypted += chr(shifted)
        elif char.islower():
            shifted = (ord(char) - ord('a') + key) % 26 + ord('a')
            encrypted += chr(shifted)
        else:
            encrypted += char
    
    return encrypted

def decrypt_name(encrypted_text, key):
    decrypted = ""
    
    for char in encrypted_text:
        if char.isupper():
            shifted = (ord(char) - ord('A') - key) % 26 + ord('A')
            decrypted += chr(shifted)
        elif char.islower():
            shifted = (ord(char) - ord('a') - key) % 26 + ord('a')
            decrypted += chr(shifted)
        else:
            decrypted += char
    
    return decrypted

# Test
full_name = "Alice"
key = 5

print("Exercise 1: Name Cipher")
print("Original:", full_name)

encrypted = encrypt_name(full_name, key)
print("Encrypted:", encrypted)

decrypted = decrypt_name(encrypted, key)
print("Decrypted:", decrypted)


#execise two

def analyze_age(dob_tuple):
    day, month, year = dob_tuple
    
    # Current date: June 21, 2026
    current_year = 2026
    current_month = 6
    current_day = 21
    
    age_years = current_year - year
    age_months = current_month - month
    age_days = current_day - day
    
    # Life stage
    if age_years < 12:
        life_stage = "Child"
    elif age_years < 18:
        life_stage = "Teen"
    elif age_years < 25:
        life_stage = "Young Adult"
    else:
        life_stage = "Adult"
    
    report = f"Age: {age_years} years. Life Stage: {life_stage}"
    return report

# Test with 3 family members
family = [
    ("Mom", (15, 3, 1975)),
    ("Brother", (10, 11, 2005)),
    ("Sister", (5, 1, 2010))
]

print("Exercise 2: Age Analyzer")
print()

for name, dob in family:
    report = analyze_age(dob)
    print(f"{name}: {report}")


    #exercise 6

def print_pattern_table(n):
        print(f"\nMultiplication Table (1 to {n}):")
        print("=" * 40)

for row in range(1, n + 1):
        for col in range(1, n + 1):
            result = row * col
            print(f"{result:4}", end="")
        print()
    
print("=" * 40)

# Test
print("Exercise 6: Multiplication Table")
print()

print_pattern_table(5)
print()
print_pattern_table(3)