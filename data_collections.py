# --- A daļa — Saraksti ---

print("--- Saraksti ---")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]   # Izveido sarakstu ar 5+ skaitļiem

numbers.append(10)                      # Pievieno elementu

removed = numbers.pop()                 # Dzēš pēdējo elementu (un 
numbers.append(removed)                 #atkal pievieno, lai saglabātu 1-10 piemēru)

# Aprēķina summu un vidējo ar for ciklu
total = 0
count = 0

for num in numbers:
    total += num
    count += 1

average = total / count

print(f"Summa: {total}, Vidējais: {average}")

# Filtrē pāra skaitļus
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print(f"Pāra skaitļi: {even_numbers}")

# Šķēlumi (slice)
print(f"Pirmie 3: {numbers[:3]}, Pēdējie 2: {numbers[-2:]}")
print(f"Katrs otrais elements: {numbers[::2]}")


# --- B daļa — Vārdnīcas ---

print("\n--- Vārdnīcas ---")

studenti = {
    "Anna": 85,
    "Jānis": 72,
    "Līga": 95
}

# Pievieno jaunu studentu
studenti["Mārtiņš"] = 88

# Maina esošu atzīmi
studenti["Jānis"] = 75

# Iterē pa vārdnīcu
for name, grade in studenti.items():
    print(f"{name}: {grade}")

# Atrod studentu ar augstāko atzīmi
best_name = ""
best_grade = 0

for name, grade in studenti.items():
    if grade > best_grade:
        best_grade = grade
        best_name = name

print(f"Labākais students: {best_name} ({best_grade})")


# --- C daļa — Kombinācija ---

print("\n--- Studenti ar atzīmi >= 80 ---")

students_list = [
    {"name": "Anna", "grade": 85},
    {"name": "Jānis", "grade": 75},
    {"name": "Līga", "grade": 95},
    {"name": "Mārtiņš", "grade": 88}
]

# Filtrē studenti ar atzīmi >= 80
filtered_students = []

for student in students_list:
    if student["grade"] >= 80:
        filtered_students.append(student)

# Izvade ar enumerate un f-string
for index, student in enumerate(filtered_students, start=1):
    print(f"{index}. {student['name']} — {student['grade']}")