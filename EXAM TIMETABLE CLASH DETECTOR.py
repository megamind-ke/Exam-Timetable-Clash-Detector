import csv
from pathlib import Path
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
                if exam_A["room"] == exam_B["room"]:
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
            if exam_A_start < exam_B_end and exam_B_start < exam_A_end:
                if exam_A["room"] == exam_B["room"]:
                    room_clashes.append((exam_A, exam_B))
                common_students = []
                for student in students:
                    take_A = exam_A["unit"] in student["units"]
                    take_B = exam_B["unit"] in student["units"]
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
    appear = 1
    unit_appearance = []
    for i, unit_1 in enumerate(unit_clashes):
        for j in range(i + 1, len(unit_clashes)):
            unit_2 = unit_clashes[j]
            if unit_1 == unit_2:
                appear += 1
                unit_appearance.append({"unit": unit_1, "appearance": appear})
                unit_most = unit_appearance[0]
                for unit in unit_appearance:
                    most = unit_most["appearance"]
                    if unit["appearance"] > most:
                        most = unit["appearance"]
                        most_clashing_unit = unit["unit"]
    print(most_clashing_unit, ":Unit with the most clashes")
    i = 0
    while i < len(student_clashes):
        i += 1
    print(i,":clashes per student")
    print(student_clashes)
def register_students():
    name = input("enter student name: ").lower()
    units_input = input("Enter units seperated by commas: ")
    units = [unit.strip()
             for unit in units_input.replace(";",",").split(",")
             if unit.strip()]
    unit = list(dict.fromkeys(units))
    with open("students.csv","a",newline="")as file:
        writer = csv.writer(file)
        writer.writerow([name,";".join(units)])
    print("Student registered Successfully!")
    students.append({
        "name":name,
        "units":units_input
    })
    print(students)
def register_exams():
    unit = input("Enter unit: ").lower()
    start = input("Enter Start time: ")
    end = input("Enter End time: ")
    room = input("Enter room: ")
    with open("exam_slots.csv","a",newline="")as file:
        writer = csv.writer(file)
        writer.writerow([unit,start,end,room])
    print("Examination Added Successfully!")
    exam_slots.append({
        "unit":unit,
        "start":start,
        "end":end,
        "room":room
    })
    print(exam_slots)
main_menu = input("Enter function:1-Room Clashes 2-Exam clashes 3-Register students 4-Register Exams: ")
if main_menu == "1":
    room_clash()
elif main_menu == "2":
    clashes()
elif main_menu == "3":
    register_students()
elif main_menu == "4":
    register_exams()
else:
    print("Screen closed!-invalid input")




