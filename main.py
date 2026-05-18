# main.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random
import os

# -----------------------------------
# CREATE REQUIRED FOLDERS
# -----------------------------------

os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# -----------------------------------
# GENERATE SYNTHETIC EXPENSE DATA
# -----------------------------------

categories = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Health"
]

payment_methods = [
    "Cash",
    "UPI",
    "Credit Card",
    "Debit Card"
]

data = []

start_date = datetime(2025, 1, 1)

# Generate 180 days of expenses
for i in range(180):

    current_date = start_date + timedelta(days=i)

    # Random number of transactions per day
    for j in range(random.randint(1, 4)):

        category = random.choice(categories)

        amount = random.randint(100, 5000)

        payment = random.choice(payment_methods)

        description = f"{category} expense"

        data.append([
            current_date.strftime("%Y-%m-%d"),
            category,
            amount,
            payment,
            description
        ])

# -----------------------------------
# CREATE DATAFRAME
# -----------------------------------

df = pd.DataFrame(
    data,
    columns=[
        "Date",
        "Category",
        "Amount",
        "Payment_Method",
        "Description"
    ]
)

# -----------------------------------
# SAVE DATASET
# -----------------------------------

csv_path = "data/expense_data.csv"

df.to_csv(csv_path, index=False)

print("Expense dataset created successfully!")

# -----------------------------------
# LOAD DATASET
# -----------------------------------

df = pd.read_csv(csv_path)

# -----------------------------------
# DATA CLEANING
# -----------------------------------

# Remove missing values
df.dropna(inplace=True)

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Create Month column
df["Month"] = df["Date"].dt.strftime("%Y-%m")

# -----------------------------------
# EXPENSE ANALYSIS
# -----------------------------------

# Total Spending
total_spending = df["Amount"].sum()

# Category-wise Spending
category_analysis = (
    df.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

# Monthly Spending
monthly_analysis = (
    df.groupby("Month")["Amount"]
    .sum()
)

# Payment Method Analysis
payment_analysis = (
    df.groupby("Payment_Method")["Amount"]
    .sum()
)

# Daily Spending
daily_spending = (
    df.groupby("Date")["Amount"]
    .sum()
)

# Highest Spending Category
highest_category = category_analysis.idxmax()

# Average Daily Spending
average_daily_spending = daily_spending.mean()

# -----------------------------------
# PRINT INSIGHTS
# -----------------------------------

print("\nPROJECT INSIGHTS")
print("-" * 40)

print(f"Total Spending: ₹{total_spending:,.2f}")

print(f"Highest Spending Category: {highest_category}")

print(f"Average Daily Spending: ₹{average_daily_spending:,.2f}")

print("\nCategory-wise Spending")
print(category_analysis)

print("\nMonthly Spending")
print(monthly_analysis)

# -----------------------------------
# DATA VISUALIZATION
# -----------------------------------

sns.set(style="whitegrid")

# -----------------------------------
# 1. CATEGORY-WISE BAR CHART
# -----------------------------------

plt.figure(figsize=(10, 5))

category_analysis.plot(kind="bar")

plt.title("Category-wise Spending")

plt.xlabel("Category")

plt.ylabel("Amount")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("outputs/category_spending_bar_chart.png")

plt.close()

# -----------------------------------
# 2. MONTHLY SPENDING LINE CHART
# -----------------------------------

plt.figure(figsize=(10, 5))

monthly_analysis.plot(marker="o")

plt.title("Monthly Spending Trend")

plt.xlabel("Month")

plt.ylabel("Amount")

plt.grid(True)

plt.tight_layout()

plt.savefig("outputs/monthly_spending_trend.png")

plt.close()

# -----------------------------------
# 3. PAYMENT METHOD PIE CHART
# -----------------------------------

plt.figure(figsize=(8, 8))

payment_analysis.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Payment Method Distribution")

plt.ylabel("")

plt.tight_layout()

plt.savefig("outputs/payment_method_pie_chart.png")

plt.close()

# -----------------------------------
# 4. DAILY SPENDING TREND
# -----------------------------------

plt.figure(figsize=(12, 5))

daily_spending.plot()

plt.title("Daily Spending Trend")

plt.xlabel("Date")

plt.ylabel("Amount")

plt.grid(True)

plt.tight_layout()

plt.savefig("outputs/daily_spending_trend.png")

plt.close()

# -----------------------------------
# SAVE ANALYSIS CSV FILES
# -----------------------------------

category_analysis.to_csv(
    "reports/category_analysis.csv"
)

monthly_analysis.to_csv(
    "reports/monthly_analysis.csv"
)

payment_analysis.to_csv(
    "reports/payment_analysis.csv"
)

# -----------------------------------
# REPORT GENERATION
# -----------------------------------

report_path = "reports/expense_summary_report.txt"

with open(report_path, "w", encoding="utf-8") as file:

    file.write("PERSONAL EXPENSE TRACKER REPORT\n")

    file.write("=" * 50 + "\n\n")

    file.write(
        f"Total Spending: ₹{total_spending:,.2f}\n"
    )

    file.write(
        f"Highest Spending Category: {highest_category}\n"
    )

    file.write(
        f"Average Daily Spending: ₹{average_daily_spending:,.2f}\n\n"
    )

    file.write("CATEGORY-WISE SPENDING\n")

    file.write("-" * 40 + "\n")

    file.write(category_analysis.to_string())

    file.write("\n\n")

    file.write("MONTHLY SPENDING\n")

    file.write("-" * 40 + "\n")

    file.write(monthly_analysis.to_string())

# -----------------------------------
# FINAL OUTPUT
# -----------------------------------

print("\nCharts saved successfully in outputs folder")

print("Reports generated successfully in reports folder")

print("\nPROJECT COMPLETED SUCCESSFULLY!")