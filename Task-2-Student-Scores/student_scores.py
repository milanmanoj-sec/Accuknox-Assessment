import requests
import matplotlib.pyplot as plt

performance_response = requests.get(
    "https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/student_performances",
    timeout=10
)

students_response = requests.get(
    "https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/students",
    timeout=10
)

performance_data = performance_response.json()
students_data = students_response.json()

print("Performance API Status:", performance_response.status_code)
print("Students API Status:", students_response.status_code)

print("Total performance records:", len(performance_data))
print("Total students:", len(students_data))

student_lookup = {}

for student in students_data:
    student_lookup[student["id"]] = student["full_name"]

student_scores = {}

for performance in performance_data:
    student_id = performance["student_id"]
    score = performance["score"]

    if student_id not in student_scores:
        student_scores[student_id] = []

    student_scores[student_id].append(score)

student_averages = {}

for student_id, scores in student_scores.items():
    average = sum(scores) / len(scores)
    student_name = student_lookup[student_id]

    student_averages[student_name] = average

print("\nStudent Average Scores:")

for student_name, average in student_averages.items():
    print(student_name, ":", round(average, 2))

student_names = list(student_averages.keys())
average_scores = list(student_averages.values())

sorted_data = sorted(
    zip(student_names, average_scores),
    key=lambda item: item[1]
)

student_names = [item[0] for item in sorted_data]
average_scores = [item[1] for item in sorted_data]

plt.figure(figsize=(16, 24))

bars = plt.barh(student_names, average_scores)
plt.bar_label(bars, fmt="%.2f", padding=3)

plt.xlabel("Average Score")
plt.ylabel("Student Name")
plt.title("Average Student Performance")
plt.yticks(fontsize=9)

plt.tight_layout(pad=3)
plt.savefig("student_performance_chart.png", dpi=300, bbox_inches="tight")
plt.show()
