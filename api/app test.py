from fastapi import FastAPI
import psycopg2
import pandas as pd

app = FastAPI()

# ---------------- DATABASE CONNECTION ---------------- #

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="hr_db",
        user="postgres",
        password="password"
    )

# ---------------- LOAD DATA FOR CHATBOT ---------------- #

df = pd.read_csv('../data/employee_data.csv')

def chatbot_response(query):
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
        return dept_counts.to_string()

    else:
        return "Sorry, I don't understand the question yet."

# ---------------- BASIC ROUTES ---------------- #

@app.get("/")
def home():
    return {"message": "AI HR Analytics API Running 🚀"}

# ---------------- EMPLOYEE APIs ---------------- #

@app.get("/employees")
def get_employees():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return {"employees": data}

@app.get("/top-performer")
def top_performer():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM employees
        ORDER BY performance_score DESC
        LIMIT 1
    """)

    data = cursor.fetchone()

    cursor.close()
    conn.close()

    return {"top_performer": data}

# ---------------- CHATBOT API ---------------- #

@app.get("/chat")
def chat(query: str):
    response = chatbot_response(query)
    return {
        "query": query,
        "response": response
    }