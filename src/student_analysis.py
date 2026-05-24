import pandas as pd
import matplotlib.pyplot as plt

# Load data
students = pd.read_csv("../data/student_data.csv")

print("Dataset:\n")
print(students)

print("\nDataset Info")
students.info()


print("\nMissing Values")
print(students.isnull().sum())


print("\nStatistics")
print(students.describe())


print("\nAverage Marks")

print(students["marks"].mean())


print("\nHighest Scorer")

highest = students.loc[students["marks"].idxmax()]

print(highest)


print("\nCorrelation Matrix")

print(
    students[
        [
            "study_hours",
            "attendance",
            "sleep_hours",
            "marks"
        ]
    ].corr()
)

#visualization
plt.figure(figsize=(8,5))

plt.scatter(students["study_hours"],students["marks"],color="red")

plt.xlabel("Study Hours")

plt.ylabel("Marks")

plt.title("Study Hours vs Marks")

plt.savefig("../visuals/study_vs_marks.png")

plt.show()

#attendance chart
plt.figure(figsize=(8,5))

plt.bar(students["name"],students["attendance"],color="green")

plt.xticks(rotation=45)

plt.title("Attendance")

plt.savefig("../visuals/attendance.png")

plt.show()

#histogram
plt.figure(figsize=(8,5))

plt.hist(students["marks"])

plt.xlabel("Marks")

plt.ylabel("Frequency")

plt.title("Marks Distribution")

plt.savefig("../visuals/marks_distribution.png")

plt.show()