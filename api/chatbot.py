import pandas as pd

# Load data
df = pd.read_csv('../data/employee_data.csv')

def get_response(query):
    query = query.lower()

    if "highest salary" in query:
        emp = df.loc[df['salary'].idxmax()]
        return f"{emp['name']} has the highest salary: {emp['salary']}"

    elif "top performer" in query:
        emp = df.loc[df['performance_score'].idxmax()]
        return f"{emp['name']} is the top performer with score {emp['performance_score']}"

    elif "average salary" in query:
        avg = df['salary'].mean()
        return f"The average salary is {avg:.2f}"

    elif "department" in query:
        dept_counts = df['department'].value_counts()
        return str(dept_counts)

    else:
        return "Sorry, I don't understand the question yet."