import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": ["Amit", "Priya", "Rahul", "Sneha", "Rohan"],
    "Maths": [85, 92, 68, 95, 75],
    "Science": [80, 88, 72, 91, 78],
    "English": [78, 90, 75, 94, 82]
}

df = pd.DataFrame(data)


df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

print("STUDENT PERFORMANCE ANALYSIS")
print(df)


print("\nClass Average:", df["Average"].mean())

plt.bar(df["Student"], df["Average"])
plt.title("Student Performance Analysis")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.savefig("student_performance.png")
plt.show()