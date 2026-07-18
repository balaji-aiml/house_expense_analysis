import numpy as np
import pandas as pd
import datetime as dt
import visualization as vs

# Load the expenses data
df = pd.read_csv("expense_analysis\expenses.csv")
df["Date"] = pd.to_datetime(df["Date"])

#to calculate the total expenses for each category
def yearly_expenses_by_category(year):
    yearly_data = df[df["Date"].dt.year == year]
    category_expenses = yearly_data.groupby("Category")["Amount"].sum()
    vs.plot_category_expenses(category_expenses)
    return category_expenses

# Calculate total expenses for each category
def total_expenses_by_category():
    category_expenses = df.groupby("Category")["Amount"].sum()
    vs.plot_category_expenses(category_expenses)
    return category_expenses

#calculate total expenses for each month
def monthly_expenses_by_category(year, month):
    monthly_data = df[(df["Date"].dt.year == year) & (df["Date"].dt.month == month)]
    category_expenses = monthly_data.groupby("Category")["Amount"].sum()
    vs.plot_category_expenses(category_expenses)
    return category_expenses

#calculate total expenses for each week
def weekly_expenses_by_category(year, week):
    weekly_data = df[(df["Date"].dt.year == year) & (df["Date"].dt.isocalendar().week == week)]
    category_expenses = weekly_data.groupby("Category")["Amount"].sum()
    vs.plot_category_expenses(category_expenses)
    return category_expenses

#calculate total expenses for each day
def daily_expenses_by_category(year, month, day):
    daily_data = df[(df["Date"].dt.year == year) & (df["Date"].dt.month == month) & (df["Date"].dt.day == day)]
    category_expenses = daily_data.groupby("Category")["Amount"].sum()
    vs.plot_category_expenses(category_expenses)
    return category_expenses

#calculate total expenses for each category in a specific date range
def expenses_by_category_in_date_range(start_date, end_date):
    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)
    date_range_data = df[(df["Date"] >= start_date) & (df["Date"] <= end_date)]
    category_expenses = date_range_data.groupby("Category")["Amount"].sum()
    vs.plot_category_expenses(category_expenses)
    return category_expenses

