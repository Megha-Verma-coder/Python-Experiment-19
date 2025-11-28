# Simple Pandas Demo: Load files and create a DataFrame

import pandas as pd

# Load a CSV file
csv_data = pd.read_csv('students.csv')
print("CSV File Data:")
print(csv_data)

# Load an Excel file
excel_data = pd.read_excel('marks.xlsx')
print("" \
"Excel File Data:")
print(excel_data)

# Create a DataFrame from a dictionary
student_info = {
    'Name': ['Amit', 'Sara', 'John'],
    'Age': [20, 21, 19],
    'Grade': ['A', 'B', 'A']
}

df_students = pd.DataFrame(student_info)
print("Dictionary to DataFrame:")
print(df_students)