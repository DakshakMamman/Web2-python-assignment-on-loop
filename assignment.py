
"""
Task: Hundred Student Records - Filtering with Loops and Conditionals

Scenario:
The Federal University of Jos wants to analyze the performance of its students 
after conducting a nationwide online assessment. 
They have exactly 100 student records in the system.

Each student record includes:
- student_id (integer)
- name (string)
- score (0 - 100)

A sample of the dataset looks like this:

students = [
    {"id": 1, "name": "Alice", "score": 78},
    {"id": 2, "name": "Bob", "score": 45},
    {"id": 3, "name": "Charlie", "score": 92},
    ...
]

The academic board wants to classify the students into 3 separate groups 
based on their scores:

1. High Performers: score >= 70
2. Average Performers: 50 <= score < 70
3. Low Performers: score < 50

Requirements:
1. Use a loop to iterate through all student records.
2. Use conditionals to filter and classify students into 3 separate groups.
3. Each group should be identified by its name (Group Name).
4. Each group should use `student_id` as the key and a tuple `(name, score)` as the value.
5. Print the number of students in each category as a summary report.
6. print each category(3)

Example Output:
High Performers: 300,245
Average Performers: 400,512
Low Performers: 299,243


e.g. 
All High Performers: [{1: ("student1", 100)}, {32: ("student32", 90)}, ..... continously]
All Average Performers: [{1: ("student1", 100)}, {32: ("student32", 90)}, ..... continously]
All Low Performers: [{1: ("student1", 100)}, {32: ("student32", 90)}, ..... continously]

}]
Scenario:
The Federal University of Jos wants to analyze the performance of its students 
after conducting a nationwide online assessment. 
They have exactly 100 student records in the system.

Each student record includes:
- student_id (integer)
- name (string)
- score (0 - 100)

A sample of the dataset looks like this:

students = [
    {"id": 1, "name": "Alice", "score": 78},
    {"id": 2, "name": "Bob", "score": 45},
    {"id": 3, "name": "Charlie", "score": 92},
    ...
]

The academic board wants to classify the students into 3 separate groups 
based on their scores:

1. High Performers: score >= 70
2. Average Performers: 50 <= score < 70
3. Low Performers: score < 50equirements:
1. Use a loop to iterate through all student records.
2. Use conditionals to filter and classify students into 3 separate groups.
3. Each group should be identified by its name (Group Name).
4. Each group should use `student_id` as the key and a tuple `(name, score)` as the value.
5. Print the number of students in each category as a summary report.
6. print each category(3)

Example Output:
High Performers: 300,245
Average Performers: 400,512
Low Performers: 299,243


e.g. 
All High Performers: [{1: ("student1", 100)}, {32: ("student32", 90)}, ..... continously]
All Average Performers: [{1: ("student1", 100)}, {32: ("student32", 90)}, ..... continously]
All Low Performers: [{1: ("student1", 100)}, {32: ("student32", 90)}, ..... continously]

students = [{'id': 1, 'name': 'Student1', 'score': 68}, {'id': 2, 'name': 'Student2', 'score': 86},
"""
#SOLUTION
students = [
    {"id": 1, "name": "Alice", "score": 78},
    {"id": 2, "name": "Bob", "score": 45},
    {"id": 3, "name": "Charlie", "score": 92},
    {"id": 4, "name": "Dorcas", "score": 50},
    {"id": 5, "name": "Tom", "score": 67},
    {"id": 6, "name": "Jarry", "score": 84},
    {"id": 7, "name": "Grace", "score": 33},
    {"id": 8, "name": "Zara", "score": 71},
    {"id": 9, "name": "Zainab", "score": 59},
    {"id": 10, "name": "Mubabrak", "score": 47},
    {"id": 11, "name": "Silas", "score": 73},
    {"id": 12, "name": "Bello", "score": 66},
    {"id": 13, "name": "Aisha", "score": 88},
    {"id": 14, "name": "Wumi", "score": 42},
    {"id": 15, "name": "Dami", "score": 51},
    {"id": 16, "name": "Ruthie", "score": 95},
    {"id": 17, "name": "oluwale", "score": 62},
    {"id": 18, "name": "Chenemerem", "score": 48},
    {"id": 19, "name": "Akpabio", "score": 36},
    {"id": 20, "name": "Taliban", "score": 75}
]
high_performance = []
average_Performers = []
low_Performers = []
for i in students:
    if i["score"] >= 70 and i["score"] <=100:
        high_performance.append({i["id"]: (i["name"], i["score"])})
    elif  50 <= i["score"] < 70:
        average_Performers.append({i["id"]: (i["name"], i["score"])})
    else:
        low_Performers.append({i["id"]: (i["name"], i["score"])})
print(f"High Performers: {len(high_performance)}")
print(f"Average Performers: {len(average_Performers)}")
print(f"Low Performers: {len(low_Performers)}\n")

print("All High Performers:", high_performance)
print("All Average Performers:", average_Performers)
print("All Low Performers:", low_Performers)
