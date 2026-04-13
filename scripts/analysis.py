import pandas as pd

df = pd.read_csv('../data/employee_data.csv')

# Top performer
top_performer = df.loc[df['performance_score'].idxmax()]

# Average salary by department
avg_salary = df.groupby('department')['salary'].mean()

print("Top Performer:")
print(top_performer)

print("\nAverage Salary by Department:")
print(avg_salary)