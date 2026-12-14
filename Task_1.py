import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Assumes employees.csv has columns: id, department, salary
df = pd.read_csv("employees.csv")
df["department"] = df["department"].str.strip().str.title()

# ---------- 1. Bar chart: average salary per department ----------
avg = df.groupby("department")["salary"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(avg.index, avg.values, color="steelblue")
ax.bar_label(bars, labels=[f"{v:,.0f}" for v in avg.values], padding=3)
ax.set_title("Average Salary per Department")
ax.set_xlabel("Department")
ax.set_ylabel("Average Salary")
fig.tight_layout()
fig.savefig("bar_avg_salary.png", dpi=150)
plt.close(fig)

# ---------- 2. Histogram: salaries, 5 bins ----------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["salary"], bins=5, color="seagreen", edgecolor="black")
ax.set_title("Salary Distribution")
ax.set_xlabel("Salary")
ax.set_ylabel("Number of Employees")
fig.tight_layout()
fig.savefig("hist_salary.png", dpi=150)
plt.close(fig)

# ---------- 3. Scatter: id vs salary, coloured by department ----------
fig, ax = plt.subplots(figsize=(8, 5))
for dept, g in df.groupby("department"):
    ax.scatter(g["id"], g["salary"], label=dept, s=60)
ax.set_title("Employee ID vs Salary")
ax.set_xlabel("Employee ID")
ax.set_ylabel("Salary")
ax.legend(title="Department")
fig.tight_layout()
fig.savefig("scatter_id_salary.png", dpi=150)
plt.close(fig)

# ---------- 4. Line chart: monthly sales with markers ----------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(months, sales, marker="o", color="darkorange")
ax.set_title("Monthly Sales (Jan-Jun)")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig("line_monthly_sales.png", dpi=150)
plt.close(fig)

# ---------- BONUS: all four charts on one figure ----------
fig, axs = plt.subplots(2, 2, figsize=(14, 10))

b = axs[0, 0].bar(avg.index, avg.values, color="steelblue")
axs[0, 0].bar_label(b, labels=[f"{v:,.0f}" for v in avg.values], padding=3)
axs[0, 0].set_title("Average Salary per Department")
axs[0, 0].set_xlabel("Department")
axs[0, 0].set_ylabel("Average Salary")

axs[0, 1].hist(df["salary"], bins=5, color="seagreen", edgecolor="black")
axs[0, 1].set_title("Salary Distribution")
axs[0, 1].set_xlabel("Salary")
axs[0, 1].set_ylabel("Number of Employees")

for dept, g in df.groupby("department"):
    axs[1, 0].scatter(g["id"], g["salary"], label=dept, s=50)
axs[1, 0].set_title("Employee ID vs Salary")
axs[1, 0].set_xlabel("Employee ID")
axs[1, 0].set_ylabel("Salary")
axs[1, 0].legend(title="Department")

axs[1, 1].plot(months, sales, marker="o", color="darkorange")
axs[1, 1].set_title("Monthly Sales (Jan-Jun)")
axs[1, 1].set_xlabel("Month")
axs[1, 1].set_ylabel("Sales")
axs[1, 1].grid(True, alpha=0.3)

fig.tight_layout()
fig.savefig("all_charts.png", dpi=150)
plt.close(fig)

print("Saved: bar_avg_salary.png, hist_salary.png, scatter_id_salary.png, "
"line_monthly_sales.png, all_charts.png")