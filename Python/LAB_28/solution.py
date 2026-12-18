import pandas as pd
print("="*50)
print("      Employee Records Management System")
print("="*50, "\n")


# Create the employee data as dictionaries of column names and values.
employees={
    "Emp_Id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Name": ['John', 'Jane', 'Jim', 'Jill', 'Jack', 'Emma', 'Ryan', 'Sophia', 'David', 'Lisa'],
    "Department": ['HR', 'Finance', 'IT', 'Marketing', 'Sales', 'HR', 'Finance', 'IT', 'Marketing', 'Sales'],
    "Salary": [50000, 60000, 70000, 80000, 90000, 55000, 65000, 75000, 85000, 95000],
}

# Convert the employee data into a pandas DataFrame.
df = pd.DataFrame(employees)

# Display the complete DataFrame, its shape, column names, and first three rows.
print(df.to_string(index=False))
print("\nDataFrame shape:", df.shape)
print("DataFrame columns:", df.columns)
print("First 3 rows of the DataFrame:\n", df.head(3))

# Calculate and display salary statistics.
print(f"\nMinimum salary: {df['Salary'].min()}")
print(f"Maximum salary: {df['Salary'].max()}")
print(f"Mean salary: {df['Salary'].mean()}")

#add a new column for bonus, which is 10% of the salary.
df['Bonus'] = df['Salary'] * 0.10
print("\nDataFrame with Bonus column:\n", df.to_string(index=False))

# input from user about department to filter employees.
department_input = input("\nEnter the department to filter employees (HR, Finance, IT, Marketing, Sales): ")
# Filter and display employees based on the department input, ignoring case sensitivity.
print(df[df['Department'].str.lower() == department_input.lower()])

