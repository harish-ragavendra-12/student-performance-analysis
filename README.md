# Student Performance Analysis using Python

## Project Overview

This project analyzes student academic performance using Python and Exploratory Data Analysis (EDA). The goal is to understand how factors like study hours, attendance, and sleep hours influence student marks.

The project performs data cleaning, statistical analysis, correlation analysis, and data visualization to identify useful insights.

---

## Problem Statement

Analyze student performance data and determine whether study habits and attendance patterns affect marks.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- CSV Dataset
- PyCharm IDE

---

## Project Structure

```text
student_performance_analysis/
│
├── data/
│   └── student_data.csv
│
├── src/
│   └── student_analysis.py
│
├── visuals/
│   ├── study_vs_marks.png
│   ├── attendance.png
│   └── marks_distribution.png
│
├── README.md
└── requirements.txt
```

---

## Dataset Columns

| Column | Description |
|----------|-------------|
| student_id | Unique student ID |
| name | Student name |
| study_hours | Daily study hours |
| attendance | Attendance percentage |
| sleep_hours | Daily sleep hours |
| marks | Marks scored |

---

## Features Implemented

✔ Load CSV data using Pandas

✔ Dataset information analysis

✔ Missing value detection

✔ Statistical summary

✔ Average marks calculation

✔ Highest scorer identification

✔ Correlation matrix generation

✔ Data visualization

---

## Exploratory Data Analysis Performed

### Dataset Information

- Checked dataset structure
- Verified data types
- Identified missing values

### Statistical Analysis

Used:

```python
students.describe()
```

Generated:

- Mean
- Standard deviation
- Minimum value
- Maximum value
- Quartiles

---

## Correlation Analysis

The project calculates relationships between:

- Study Hours
- Attendance
- Sleep Hours
- Marks

Example:

```python
students[
[
"study_hours",
"attendance",
"sleep_hours",
"marks"
]
].corr()
```

Purpose:

Understand whether increasing study hours, attendance, or sleep affects marks.

---

## Visualizations

### 1. Study Hours vs Marks Scatter Plot

Shows relationship between study hours and marks.

Observation:

Students with more study hours generally tend to score higher marks.

---

### 2. Attendance Bar Chart

Displays attendance percentage for all students.

Observation:

Students with high attendance generally perform better.

---

### 3. Marks Distribution Histogram

Shows distribution of marks among students.

Observation:

Most students fall in medium to high score ranges.

---

## Key Findings

- Study hours positively affect marks
- Attendance contributes to better performance
- Consistent students score higher
- Sleep may also influence performance
- Students with low study hours generally scored lower

---

## Sample Output

Average Marks:

```text
73.1
```

Highest Scorer:

```text
Kiran
Marks: 95
```

---

## How to Run Project

### Install packages

```bash
pip install pandas matplotlib numpy
```

### Run:

```bash
python src/student_analysis.py
```

---

## Future Improvements

- Add larger datasets
- Store data in SQL database
- Add machine learning prediction model
- Predict marks using Linear Regression
- Create Streamlit dashboard

---

## Resume Description

Student Performance Analysis using Python and Pandas. Performed data cleaning, exploratory data analysis, correlation analysis, and visualized relationships between study habits and academic performance using Matplotlib.