# App Service:

import sqlite3
import datetime

def __add_count_to_db(conn, id, created_at: str):
    sql = ''' INSERT INTO count_table(id,created_at) 
                VALUES(?, ?) '''
    cur = conn.cursor()
    count_data = (id, created_at)
    cur.execute(sql, count_data)
    conn.commit()

def __get_last_count_from_db(conn):
    sql = ''' SELECT COUNT(id) FROM count_table ''' 
    cur = conn.cursor()
    cur.execute(sql)
    result = cur.fetchone()
    return result[0]

def add_count(date_with_daytime):
    try:
        with sqlite3.connect('app_db.db') as conn:
            time = datetime.datetime.now()
            last_count =__get_last_count_from_db(conn)
            new_count: int = (last_count + 1)
            
            if date_with_daytime: 
                request_time = time.strftime("%Y/%m/%d %H:%M:%S")
                __add_count_to_db(conn, new_count, request_time)
                return request_time
            else:
                request_time = time.strftime("%Y/%m/%d")
                __add_count_to_db(conn, new_count, request_time)
                return request_time
            
    except sqlite3.Error as e:
        print(e)

def get_last_count():
    try:
        with sqlite3.connect('app_db.db') as conn:
            return __get_last_count_from_db(conn)
    except sqlite3.Error as e:
        print(e)    
