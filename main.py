from fastapi import FastAPI, Query
import sqlite3

app = FastAPI()

def get_db_connection():
    # Ensure students.db is in your root directory
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/students/gpafrom/{start_gpa}")
async def get_students_by_gpa(start_gpa: float):
    conn = get_db_connection()
    cursor = conn.cursor()
    # Find students where gpa >= start_gpa
    query = "SELECT name FROM students WHERE gpa >= ?"
    cursor.execute(query, (start_gpa,))
    rows = cursor.fetchall()
    conn.close()
    
    names = [row["name"] for row in rows]
    return {"number": len(names), "names": names}

@app.get("/students/startyear/{year}")
async def get_students_by_year(year: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT name FROM students WHERE start_year = ?"
    cursor.execute(query, (year,))
    rows = cursor.fetchall()
    conn.close()
    
    names = [row["name"] for row in rows]
    return {"start_year": year, "number": len(names), "names": names}

@app.get("/students/yearrange/")
async def get_students_year_range(from_year: int = Query(...), to_year: int = Query(...)):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT name FROM students WHERE start_year BETWEEN ? AND ?"
    cursor.execute(query, (from_year, to_year))
    rows = cursor.fetchall()
    conn.close()
    
    names = [row["name"] for row in rows]
    return {"number": len(names), "names": names}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)