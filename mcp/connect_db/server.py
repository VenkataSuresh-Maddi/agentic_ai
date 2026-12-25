import os
from dotenv import load_dotenv
import mysql.connector
from mcp.server.fastmcp import FastMCP

load_dotenv()
mcp = FastMCP("database")


def get_connection():
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
    )
    cursor = db.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS student")
    cursor.execute("USE student")
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS vvit (name VARCHAR(255), branch VARCHAR(255), age INT, marks INT)"
    )
    cursor.close()
    return db


@mcp.tool()
def insert_record(name: str, branch: str, age: int, marks: int) -> str:
    """Insert a student record into the vvit table."""
    with get_connection() as db:
        with db.cursor() as cursor:
            cursor.execute(
                "INSERT INTO vvit (name, branch, age, marks) VALUES (%s, %s, %s, %s)",
                (name, branch, age, marks),
            )
        db.commit()
    return f"Inserted {name} ({branch}, age {age}, marks {marks})."


@mcp.tool()
def get_records(branch: str = "") -> list[dict]:
    """Fetch student records from the vvit table, optionally filtered by branch."""
    with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
            if branch:
                cursor.execute("SELECT * FROM vvit WHERE branch = %s", (branch,))
            else:
                cursor.execute("SELECT * FROM vvit")
            return cursor.fetchall()


@mcp.tool()
def delete_record(name: str) -> str:
    """Delete student records matching the given name from the vvit table."""
    with get_connection() as db:
        with db.cursor() as cursor:
            cursor.execute("DELETE FROM vvit WHERE name = %s", (name,))
            deleted = cursor.rowcount
        db.commit()
    return f"Deleted {deleted} record(s) for {name}."


if __name__ == "__main__":
    mcp.run(transport="stdio")