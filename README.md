EXAM TIMETABLE CLASH DETECTOR

PROJECT OVERVIEW
 
The Exam Timetable Clash Detector is a Python based application developed to identify examination scheduling conflicts and check whether allocated examination rooms have sufficient capacity.
The System uses CSV files to store student registrations, examination schedules, room capacities and approved units.

PROJECT OBJECTIVES

Identify students scheduled for clashing ecxaminations
Detect examination scheduling conflicts involving the same room
Identify examination rooms whose capacities have exceeded
Determine units with the highest number of student clashes
Reject registrations containing unknown units
Generate a summary of examination clashes

TECHNOLOGY USED

Python 3
CSV
Matplotlib for data visualisation

INPUT FILES
File             Description
students.csv     Contains student names and registered units
exam_slots.csv   Contains examinations units, days, times and allocated rooms
rooms.csv        Contain room names and their maximum capacities
units.csv        Contains the list of approved exam units

NAIN SYSTEN FEATURES
Student Clash Detection
Identifies Student  registered for two or more examinations that overlap on the same day

Room Clash detection
Identifies examination rooms allocated to different examinations during overlapping time periods

Room Capacity Checking
Compares the number of students registered for an examination against the capacity of its allocated room

Unit Clash Aalysis
Identifies and ranks academic units according to their frequency of occurrence in student examination clashes

Unit Validation
Checks registered units against the approved units list and rejects unknown units

Data Management
Uses CSV files to store and retrieve student registrations and examination information

EXPECTED OUTPUTS
Student examination clash reports
Room scheduling conflict reports
Room Capacity reports
Unit Clash frequency summaries



