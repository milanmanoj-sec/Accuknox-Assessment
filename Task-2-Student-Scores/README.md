# Student Performance Analysis and Visualization

## Introduction

This project retrieves student information and assessment scores from public APIs, processes the data using Python, calculates the average assessment score for each student and visualizes the results using a horizontal bar chart.

Since a student can have multiple assessment records, the program groups scores by student ID and calculates an average before creating the chart.

The final chart displays the average scores of students who have assessment records.

## APIs Used

This project uses two API endpoints from the Curriculum Mapping and Alignment Tool mock API.

1. Student Performances API

Endpoint:
`https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/student_performances`

This API provides assessment performance records containing:
- Assessment record ID
- Assessment ID
- Student ID
- Score

2. Students API

Endpoint:
`https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/students`

This API provides student information, including:
- Student ID
- Full name
- Enrollment year

Both APIs are used together to associate assessment scores with the corresponding students.

## Technologies and Tools Used

- Python 3.15.2: Main programming language.
- Requests: Used to send GET requests and retrieve data from the APIs.
- Matplotlib: Used to create and display the horizontal bar chart.
- JSON: Used to convert API responses into Python data structures.
- VS Code: Code editor used for development.
- PowerShell: Used to run the Python program and install dependencies.

## How the Application Works

1. Fetch API Data: The program sends GET requests to the Student Performances API and Students API to retrieve the required information.

2. Convert API Responses: The responses are converted from JSON into Python data structures for further processing.

3. Create Student Lookup: A dictionary is created using student IDs as keys and student names as values. This helps identify students using their IDs.

4. Group Assessment Scores: The program goes through the performance records and groups all assessment scores belonging to the same student ID.

5. Calculate Average Scores: The average assessment score is calculated for each student using the sum of their scores divided by the number of assessments.

6. Match Student Names: Each calculated average is associated with the corresponding student's name using the student lookup dictionary.

7. Prepare Chart Data: Student names and their average scores are converted into lists and sorted by average score in ascending order.

8. Create Visualization: Matplotlib generates a horizontal bar chart displaying each student's average score. Numerical labels are added to the bars for clarity.

9. Save the Chart: The generated chart is saved as `student_performance_chart.png` with a resolution of 300 DPI.

## Testing and Results

The application was executed successfully and the following results were observed:

| Test | Result |
|---|---|
| Student Performances API | HTTP 200 |
| Students API | HTTP 200 |
| Performance records retrieved | 100 |
| Student records retrieved | 100 |
| Students with assessment records | 64 |
| Highest average score | 82.00 |
| Lowest average score | 26.00 |
| Chart generation | Successful |
| Chart image export | Successful |

*Calculation Verification*

The average calculation was checked using individual assessment records.

- Olivia Walker: Score `[73]`, calculated average `73.0`.
- Fatima Young: Scores `[63, 58]`, calculated average `60.5`.

Both results matched the averages produced by the application.

The final chart was saved as `student_performance_chart.png` in the project folder.

## Limitations

- The application does not currently implement explicit HTTP error handling using `raise_for_status()`.
- It assumes that both APIs return valid JSON data in the expected format.
- The application does not handle missing student IDs or malformed assessment records.

## Project Structure

```text
Task-2-Student-Scores/
├── student_scores.py
├── student_performance_chart.png
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/milanmanoj-sec/Accuknox-Assessment.git
```

### 2. Navigate to the project directory

```bash
cd Accuknox-Assessment/Task-2-Student-Scores
```

### 3. Install the required libraries

Requirements:
- Python 3.x
- Requests
- Matplotlib

```bash
python -m pip install requests matplotlib
```

### 4. Run the Python program

```bash
python student_scores.py
```

The program retrieves data from both APIs, calculates the average assessment scores, generates a horizontal bar chart and saves it as `student_performance_chart.png`.

An active internet connection is required to retrieve API data.