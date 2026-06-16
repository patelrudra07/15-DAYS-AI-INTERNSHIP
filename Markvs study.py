import numpy as np
import matplotlib.pyplot as plt

# Step 1: Dataset
hours = np.array([1, 2, 3, 4, 5, 6, 7, 8])
marks = np.array([35, 40, 50, 55, 65, 70, 80, 85])

# Step 2: Simple Linear Regression (Manual Formula)

n = len(hours)

sum_x = np.sum(hours)
sum_y = np.sum(marks)
sum_xy = np.sum(hours * marks)
sum_x2 = np.sum(hours ** 2)

# Calculate slope (m)
m = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)

# Calculate intercept (c)
c = (sum_y - m * sum_x) / n

print("Slope (m) =", m)
print("Intercept (c) =", c)

# Regression Equation
print(f"Regression Equation: Marks = {m:.2f} * Hours + {c:.2f}")

# Step 3: Plot Data Points and Regression Line

predicted_marks = m * hours + c

plt.scatter(hours, marks, label="Actual Data")
plt.plot(hours, predicted_marks, label="Regression Line")

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.legend()
plt.grid(True)
plt.show()

# Step 4: Predict Marks for New Study Hours

new_hours = float(input("Enter study hours: "))

predicted = m * new_hours + c

print(f"Predicted Marks for {new_hours} hours = {predicted:.2f}")