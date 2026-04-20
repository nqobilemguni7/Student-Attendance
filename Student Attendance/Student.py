import random
students = ["Sally", "Donnel", "Belinda", "Bridget", "Nqobile"]

name = input("Enter student name: ")

if name in students:
    print(f"{name} student in the list")
else:
    print(f"{name} student not in the list")
    