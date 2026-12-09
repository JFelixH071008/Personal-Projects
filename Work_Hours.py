import numpy as np
import pandas as pd

data = pd.read_excel("/Users/felixhuang/Documents/Code/Personal_Projects/Boekhouding.xlsx", sheet_name="December")

def calculate_hours(sheets):
    sum_hours = sum(sheets.Hours)
    sum_minutes = sum(sheets.Minutes)

    remainder_minutes = sum_minutes % 60
    extra_hours = (sum_minutes - remainder_minutes)/60

    total_hours = int(sum_hours + extra_hours)
    days_worked = len(sheets.Date)
    return total_hours, remainder_minutes, days_worked

print(calculate_hours(data))