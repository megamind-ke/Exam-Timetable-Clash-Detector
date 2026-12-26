import csv
from pathlib import Path
from collections import Counter
file_location = Path(__file__).parent
exam_slots = []
with open(file_location/"exam_slots.csv","r",encoding = "utf-8-sig",newline="")as file:
    reader = csv.DictReader(file)
    for row in reader:
        exam_slots.append(row)
def room_clash():
    for i, exam_A in enumerate(exam_slots):
        for j in range(i + 1, len(exam_slots)):
            exam_B = exam_slots[j]
            clashing = False
            if (exam_A["room"] == exam_B["room"]
                and exam_A["day"].lower() == exam_B["day"].lower()):
                exam_A_start = ((int(exam_A["start"].split(":")[0])) * 60) + (int(exam_A["start"].split(":")[1]))
                exam_A_end = ((int(exam_A["end"].split(":")[0])) * 60) + (int(exam_A["end"].split(":")[1]))
                exam_B_start = ((int(exam_B["start"].split(":")[0])) * 60) + (int(exam_B["start"].split(":")[1]))
                exam_B_end = ((int(exam_B["end"].split(":")[0])) * 60) + (int(exam_B["end"].split(":")[1]))
                if exam_A_start < exam_B_end and exam_B_start < exam_A_end:
                    clashing = True
                if clashing:
                    print("Clashing Exams!")
                    print(exam_A, "-", exam_B, ":Clashing schedule!")
exam_slots = []
with open(file_location/"exam_slots.csv","r",encoding = "utf-8-sig",newline="")as file:
    reader = csv.DictReader(file)
    for row in reader:
        exam_slots.append(row)
students = []
with open(file_location/"students.csv","r",encoding = "utf-8-sig",newline="")as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append(row)
valid_units = set()
with open(file_location / "units.csv",
          "r", encoding= "utf-8-sig", newline="")as file:
    reader = csv.DictReader(file)
    for row in reader:
        valid_units.add(row["unit"].strip().lower())
room_clashes = []
student_clashes = []
def clashes():
    for i, exam_A in enumerate(exam_slots):
        for j in range(i + 1, len(exam_slots)):
            exam_B = exam_slots[j]
            exam_A_start = ((int(exam_A["start"].split(":")[0])) * 60) + (int(exam_A["start"].split(":")[1]))
            exam_A_end = ((int(exam_A["end"].split(":")[0])) * 60) + (int(exam_A["end"].split(":")[1]))
            exam_B_start = ((int(exam_B["start"].split(":")[0])) * 60) + (int(exam_B["start"].split(":")[1]))
            exam_B_end = ((int(exam_B["end"].split(":")[0])) * 60) + (int(exam_B["end"].split(":")[1]))
            if (exam_A["day"].lower() == exam_B["day"].lower() and exam_A_start < exam_B_end and exam_B_start < exam_A_end):
                if exam_A["room"] == exam_B["room"]:
                    room_clashes.append((exam_A, exam_B))
                common_students = []
                for student in students:
                    student_units = [
                        unit.strip().lower()
                        for unit in student["units"].split(";")
                    ]
                    take_A = exam_A["unit"].lower() in student_units
                    take_B = exam_B["unit"].lower() in student_units
                    if take_A and take_B:
                        common_students.append(student["name"])
                if common_students:
                    student_clashes.append((exam_A, exam_B, common_students))
    print("ROOM CLASHES:")
    for A, B in room_clashes:
        print(A["unit"], "and", B["unit"], "in", A["room"])
    print("STUDENT ClASHES:")
    for A, B, common in student_clashes:
        print(A["unit"], "and", B["unit"])
        print("Affected students:", common)
    unit_clashes = []
    for A, B, common in student_clashes:
        unit_clashes.append(A["unit"])
        unit_clashes.append(B["unit"])
    unit_counts = Counter(unit_clashes)
    if unit_counts:
        print("Units with the most clashes: ")
        for unit,count in unit_counts.most_common():
            print(unit, ":", count)
    else:
        print("No Student clashes detected.")
    i = 0
    while i < len(student_clashes):
        i += 1
    print(i,":clashes per student")
    print(student_clashes)
def register_students():
    name = input("enter student name: ").lower()
    units_input = input("Enter units seperated by commas: ")
    invalid_units = [u for u in unit if u.lower() not in valid_units]
    if invalid_units:
        print("Unknown units:", invalid_units)
        print("Student registration cancelled.")
        return
    units = [unit.strip()
             for unit in units_input.replace(";",",").split(",")
             if unit.strip()]
    unit = list(dict.fromkeys(units))
    with open(file_location /"students.csv",
              "a",newline="")as file:
        writer = csv.writer(file)
        writer.writerow([name,";".join(unit)])
    print("Student registered Successfully!")
    students.append({
        "name":name,
        "units":";".join(unit)
    })
    print(students)
def register_exams():
    unit = input("Enter unit: ").strip().lower()
    if unit not in valid_units:
        print("Unknown unit! Examination not added.")
        return
    day = input("Enter exam day: ").strip().lower()
    start = input("Enter start time: ")
    end = input("Enter end time: ")
    room = input("Enter room: ").strip()

    with open(file_location / "exam_slots.csv",
              "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([unit, day, start, end, room])

    print("Examination added successfully!")

    exam_slots.append({
        "unit": unit,
        "day": day,
        "start": start,
        "end": end,
        "room": room
    })
def check_room_capacity():
    rooms = {}
    with open(file_location/"rooms.csv","r",newline="")as file:
        reader = csv.DictReader(file)
        for row in reader:
            rooms[row["room"]] = int(row["capacity"])
    print("\nROOM CAPACITY REPORT")
    for exam in exam_slots:
        registered_students = set()
        for student in students:
           student_units = [               
               unit.strip().lower()
               for unit in student["units"].split(";")
               ] 
           if exam["unit"].lower() in student_units:
              registered_students.add(student["name"].strip().lower())
        count = len(registered_students)
        room = exam["room"]
        if room not in rooms:
            print(room,":Unknown room")
            continue
        capacity = rooms[room]
        if count > capacity:
            print(exam["unit"],"-",room,  
                  "OVER CAPACITY! by", count-capacity)
        else:
            print(exam["unit"],"-",room,
                  "Within capacity:",count,"/",capacity)
main_menu = input("Enter function:1-Room Clashes 2-Exam clashes 3-Register students 4-Register Exams 5-Room capacity: ")
if main_menu == "1":
    room_clash()
elif main_menu == "2":
    clashes()
elif main_menu == "3":
    register_students()
elif main_menu == "4":
    register_exams()
elif main_menu == "5":
    check_room_capacity()
else:
    print("Screen closed!-invalid input")

