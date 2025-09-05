import psycopg2

def create_connection():
    try:
        conn = psycopg2.connect(
            dbname="student_db",
            user="postgres",
            password="Postgres123",
            host="localhost",
            port="5432"
        )
        cursor = conn.cursor()
        return conn, cursor
    except Exception as e:
        print("Error connecting to the database:", e)
        return None, None

def close_connection(conn, cursor):
    if cursor:
        cursor.close()
    if conn:
        conn.close()
