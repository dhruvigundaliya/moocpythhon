# -*- coding: utf-8 -*-
"""
Created on Thu Aug  6 16:21:10 2026

@author: HOME
"""

students = []
subject_total = [0, 0, 0, 0, 0]

print("===== Student Performance Analytics System =====")

for i in range(10):
    print(f"\nEnter details of Student {i+1}")

    roll = int(input("Roll Number: "))
    name = input("Name: ")

    marks = []
    total = 0

    for j in range(5):
        mark = int(input(f"Marks in Subject {j+1}: "))
        marks.append(mark)
        total += mark
        subject_total[j] += mark

    percentage = total / 5

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    student = {
        "Roll": roll,
        "Name": name,
        "Marks": tuple(marks),
        "Total": total,
        "Percentage": percentage,
        "Grade": grade
    }

    students.append(student)

class_average = sum(s["Percentage"] for s in students) / len(students)

print("\nClass Average Percentage:", round(class_average, 2))

highest = max(s["Total"] for s in students)

print("\nHighest Scorer(s):")
for s in students:
    if s["Total"] == highest:
        print(s["Name"], "-", s["Total"])

lowest = min(s["Total"] for s in students)

print("\nLowest Scorer(s):")
for s in students:
    if s["Total"] == lowest:
        print(s["Name"], "-", s["Total"])

print("\nStudents Above Class Average:")
for s in students:
    if s["Percentage"] > class_average:
        print(s["Name"], "-", round(s["Percentage"], 2))

print("\nStudents Failed in One or More Subjects:")
failed = False

for s in students:
    if any(mark < 40 for mark in s["Marks"]):
        print(s["Name"])
        failed = True

if not failed:
    print("No student failed.")

grade_dict = {}

for s in students:
    grade = s["Grade"]

    if grade not in grade_dict:
        grade_dict[grade] = []

    grade_dict[grade].append(s["Name"])

print("\nStudents Grade Wise:")

for grade in grade_dict:
    print(grade, ":", grade_dict[grade])

names = [s["Name"] for s in students]

sorted_names = sorted(names)

print("\nStudent Names in Alphabetical Order:")

for name in sorted_names:
    print(name)

first = -1
second = -1

for s in students:
    total = s["Total"]

    if total > first:
        second = first
        first = total
    elif total > second and total != first:
        second = total

print("\nSecond Highest Scorer(s):")

for s in students:
    if s["Total"] == second:
        print(s["Name"], "-", second)

subject_average = []

for total in subject_total:
    subject_average.append(total / len(students))

highest_avg = max(subject_average)
subject = subject_average.index(highest_avg) + 1

print("\nSubject with Highest Average Marks: Subject", subject)
print("Average:", round(highest_avg, 2))

print("\nDuplicate Student Names:")

seen = set()
duplicates = set()

for s in students:
    if s["Name"] in seen:
        duplicates.add(s["Name"])
    else:
        seen.add(s["Name"])

if duplicates:
    for d in duplicates:
        print(d)
else:
    print("No Duplicate Student Names.")