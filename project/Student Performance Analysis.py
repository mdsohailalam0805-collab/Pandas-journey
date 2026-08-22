import pandas as pd
import matplotlib.pyplot as plt

# Create Data
data = {
    "Name": ["Sohail", "Aman", "Rahul", "Priya", "Neha", "Waseem"],
    "Math": [85, 72, 90, 65, 78, 88],
    "Science": [80, 75, 95, 70, 82, 85],
    "English": [75, 80, 88, 72, 85, 90]
}

df = pd.DataFrame(data)

# Display Data
print(df)

# Total Marks
df["Total"] = df["Math"] + df["Science"] + df["English"]

# Average Marks
df["Average"] = df["Total"] / 3

# Display Result
print("\nStudent Result:")
print(df)

# Top Student
top_student = df.loc[df["Total"].idxmax()]

print("\nTop Student:")
print(top_student)

# Subject Average
subject_average = df[["Math", "Science", "English"]].mean()

print("\nSubject Average:")
print(subject_average)


# Visualization

# Student Total Marks
plt.figure(figsize=(8, 5))

plt.bar(df["Name"], df["Total"])

plt.title("Student Total Marks")
plt.xlabel("Students")
plt.ylabel("Total Marks")

plt.show()


# Subject Average
plt.figure(figsize=(7, 5))

plt.bar(
    subject_average.index,
    subject_average.values
)

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.show()