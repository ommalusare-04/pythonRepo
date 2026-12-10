
import numpy as np

# Student-wise marks (Maths, Science, English, Computer)
marks = np.array([
    [85, 78, 90, 88],
    [32, 45, 38, 55],
    [67, 72, 80, 75],
    [23, 30, 35, 28],
    [90, 95, 88, 92]
])

students = np.array(["Amit", "Rahul", "Priya", "Sneha", "Raj"])

# 1. Student-wise average
avg = marks.mean(axis=1)
print("Student-wise average:", avg)

# 2. Count failed subjects (marks below 40)
failed = (marks < 40).sum(axis=1)
print("Failed subjects:", failed)

# 3. Student-wise total marks
total = marks.sum(axis=1)
print("Student-wise total:", total)

# 4. Subject-wise average
subject_avg = marks.mean(axis=0)
print("Subject-wise average:", subject_avg)

# 5. Find students who need support (average below 50)
support = students[avg < 50]
print("Students needing support:", support)

# 6. Identify students scoring above 75% average
top_student = students[avg > 75]
print("Top students:", top_student)

# 7. Add grace marks without exceeding 100
grace_marks = np.where(marks < 40, marks + 5, marks)

# np.minimum ensures marks never exceed 100
grace_marks = np.minimum(grace_marks, 100)

print("Marks after grace:", grace_marks)

# 8. Updated student-wise average
new_avg = grace_marks.mean(axis=1)
print("Updated averages:", new_avg)
