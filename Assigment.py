students=[
    {"Name": "Charmi",
     "ID": "A001",
     "marks": {"python": 85,
               "java": 65,
               "C++": 70,
               "JavaScript": 75,
               "HTML": 48}},
    {"Name": "Nikhitha",
     "ID": "A002",
        "marks": {"python": 75,
                "java": 50,
                "C++": 60,
                "JavaScript": 55,
                "HTML": 39}}, 
    {"Name": "DhanaLakshmxmi",
     "ID": "A003",
     "marks": {"python": 88,
               "java": 85,
               "C++": 42,
               "JavaScript": 56,
               "HTML": 65}},
    {"Name": "Harini",
     "ID": "A004",
     "marks": {"python": 92,
                "java": 38,
                "C++": 90,
                "JavaScript": 55,
                "HTML": 90}},
    {"Name": "Hemanth",
     "ID": "A005",
     "marks": {"python": 80,
                "java": 75,
                "C++": 68,
                "JavaScript": 57,
                "HTML": 50}},
    {"Name": "suchith",
     "ID": "A006",
     "marks": {"python": 55,
                "java": 72,
                "C++": 80,
                "JavaScript": 88,
                "HTML": 85}},
    {"Name": "Sri Sai ",
     "ID": "A007",
     "marks": {"python": 68,
                "java": 85,
                "C++": 72,
                "JavaScript": 40,
                "HTML": 85}},
    {"Name": "Siddharth",
     "ID": "A008",
     "marks": {"python": 30,
                "java": 88,
                "C++": 65,
                "JavaScript": 92,
                "HTML": 88}},
    {"Name": "Manasa",
     "ID": "A009",
     "marks": {"python": 85,
                "java": 82,
                "C++": 60,
                "JavaScript": 88,
                "HTML": 65}},
    {"Name": "Mahendra",
     "ID": "A010",
     "marks": {"python": 88,
                "java": 55,
                "C++": 82,
                "JavaScript": 90,
                "HTML": 75}}
     ]
for student in students:
    marks=student["marks"]
    total_marks=sum(marks.values())
    avg_marks=total_marks/len(marks)
    print("Total Marks:", total_marks)
    print("Average Marks:", avg_marks)
    if avg_marks>=90:
        print("Grade: A")
    elif avg_marks>=75:
        print("Grade: B")
    elif avg_marks>=60:
        print("Grade: C")
    elif avg_marks>=40:
        print("Grade: D")
    else:
        print("Fail")
topper = max(students, key=lambda s: sum(s["marks"].values()))
print("Topper Name:", topper["Name"])
for student in students:
    failed_subjects = []
    for subject, marks in student["marks"].items():
        if marks < 40:
            failed_subjects.append(subject)
    if failed_subjects:
        print("Name:", student["Name"])
        print("Failed Subjects:", failed_subjects)
total_class_marks = 0
for student in students:
    total_class_marks += sum(student["marks"].values())
class_average = total_class_marks / len(students)
print("Overall Class Average:", class_average)
