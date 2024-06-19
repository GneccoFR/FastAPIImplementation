# Database Builder:

import sqlite3

def create_app_database(filename):
    conn = None
    try:
        conn = sqlite3.connect(filename)
        print(sqlite3.sqlite_version)
    except sqlite3.Error as e:
        print(e)
    finally:
        if conn:
            conn.close()

def create_app_table():
    sql_statements = [ 
        """CREATE TABLE IF NOT EXISTS count_table (
                id INTEGER PRIMARY KEY, 
                created_at STR NOT NULL
        );"""
        ]

    try:
        with sqlite3.connect('app_db.db') as conn:
            cursor = conn.cursor()
            for statement in sql_statements:
                cursor.execute(statement)
            
            conn.commit()
    except sqlite3.Error as e:
        print(e)

if __name__ == '__main__':
    create_app_database("app_db.db")
    create_app_table()
