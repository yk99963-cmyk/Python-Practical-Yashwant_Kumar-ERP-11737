# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
np.random.seed(1)
subjects = ["Maths", "Physics", "Chemistry", "English", "Python"]
ability = np.random.randint(35, 95, size=(24, 1))
marks = np.clip(ability + np.random.randint(-10, 11, size=(24, 5)), 0, 100)
df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, 25)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 60, 75, 90, 100],
                     labels=["F", "D", "C", "B", "A"], right=False)
averages = df[subjects].mean()
print(averages.round(2))
print(df["Grade"].value_counts())

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages, color=["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"], label="Average marks")
ax.bar_label(bars, fmt="%.1f")
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close(fig)

# (b) Pie chart
counts = df["Grade"].value_counts()
counts = counts[counts > 0]
explode = [0.1 if i == counts.values.argmax() else 0 for i in range(len(counts))]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(title="Grade", loc="upper right")
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="teal", edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
ax.grid(True, linestyle="--", alpha=0.6)
ax.legend()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close(fig)
print("Saved bar_chart.png, pie_chart.png, histogram.png")
