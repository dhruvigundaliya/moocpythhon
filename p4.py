# -*- coding: utf-8 -*-
"""
Created on Thu Aug 13 16:36:42 2026

@author: HOME
"""

import numpy as np

batch = input("Enter Batch Name: ").strip()

parts = batch.split("-")
department = parts[-1].replace("_", " ").strip()

subjects = ("Python", "DBMS", "Data Structure", "Networking", "Operating System")

students = []

print("\nEnter names of 10 students:")

for i in range(10):
    name = input(f"Student {i + 1} Name: ").strip()
    students.append(name)

roll_numbers = range(1, 11)

marks = np.zeros((10, 5), dtype=int)

print("\nEnter marks out of 100:")

for i in range(10):
    print(f"\n{students[i]}")

    for j in range(5):
        marks[i][j] = int(input(f"{subjects[j]}: "))

totals = np.sum(marks, axis=1)
percentages = totals / 5

subject_averages = np.mean(marks, axis=0)

highest_marks = np.max(marks)
lowest_marks = np.min(marks)

highest_student_index = np.argmax(totals)
lowest_student_index = np.argmin(totals)

class_average = np.mean(percentages)

highest_subject_index = np.argmax(subject_averages)
lowest_subject_index = np.argmin(subject_averages)

print("\n========== STUDENT DETAILS ==========")

for i in range(10):
    print(
        roll_numbers[i],
        students[i],
        "Total:",
        totals[i],
        "Percentage:",
        round(percentages[i], 2)
    )

print("\n========== SUBJECT AVERAGES ==========")

for i in range(5):
    print(subjects[i], ":", round(subject_averages[i], 2))

print("\nHighest Marks in Class:", highest_marks)
print("Lowest Marks in Class:", lowest_marks)

print(
    "\nHighest Scoring Student:",
    students[highest_student_index],
    "-",
    totals[highest_student_index]
)

print(
    "Lowest Scoring Student:",
    students[lowest_student_index],
    "-",
    totals[lowest_student_index]
)

print("\nOverall Class Average Percentage:", round(class_average, 2))

print(
    "Subject with Highest Average:",
    subjects[highest_subject_index],
    "-",
    round(subject_averages[highest_subject_index], 2)
)

print(
    "Subject with Lowest Average:",
    subjects[lowest_subject_index],
    "-",
    round(subject_averages[lowest_subject_index], 2)
)

print("\nMarks of First 3 Students in Last 2 Subjects:")
print(marks[:3, -2:])

search_subject = input("\nEnter subject to search: ").strip()

if search_subject in subjects:
    print(
        search_subject,
        "exists at index",
        subjects.index(search_subject)
    )
else:
    print(search_subject, "does not exist.")

distinction_students = []

for i in range(10):
    if percentages[i] >= 85:
        distinction_students.append(students[i])

failed_students = []

for i in range(10):
    if np.any(marks[i] < 40):
        failed_students.append(students[i])

above_average_students = []

for i in range(10):
    if percentages[i] > class_average:
        above_average_students.append(students[i])

reverse_names = students[::-1]

alphabetical_names = sorted(students)

print("\n========== PERFORMANCE ANALYTICS ==========")

print("\nDistinction Students:")
print(distinction_students)

print("\nStudents Failed in One or More Subjects:")
print(failed_students)

print("\nStudents Above Class Average:")
print(above_average_students)

print("\nNames in Reverse Order:")
print(reverse_names)

print("\nNames in Alphabetical Order:")
print(alphabetical_names)

print("\n========== ACADEMIC REPORT ==========")

print("Batch Name                  :", batch)
print("Department Name             :", department)
print("Total Number of Students   :", len(students))
print("Class Average Percentage    :", round(class_average, 2))
print(
    "Highest Scoring Student     :",
    students[highest_student_index]
)
print(
    "Lowest Scoring Student      :",
    students[lowest_student_index]
)
print(
    "Highest Average Subject     :",
    subjects[highest_subject_index]
)
print(
    "Lowest Average Subject      :",
    subjects[lowest_subject_index]
)
print("Number of Distinction Holders:", len(distinction_students))
print("Number of Failed Students    :", len(failed_students))