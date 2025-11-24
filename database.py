import pymysql
from tkinter import messagebox

conn = None
cursor = None
def connect_database():
    global mycursor,conn
    try:

        conn=pymysql.connect(host='localhost',user='root',password='1234',database="employee_data")
        mycursor=conn.cursor()
    except:
        messagebox.showerror('Error','Something went wrong,please try again')
        return
    mycursor.execute('CREATE DATABASE IF NOT  EXISTS employee_data')
    mycursor.execute('USE employee_data')
    mycursor.execute('CREATE TABLE IF NOT EXISTS data(Id VARCHAR(20),Name VARCHAR(50),Phone VARCHAR(15),Role VARCHAR(50),Gender VARCHAR(20),Salary DECIMAL(10,2))')
    mycursor.execute('CREATE TABLE IF NOT EXISTS users(username VARCHAR(50) PRIMARY KEY, password VARCHAR(255))')
    conn.commit()


def get_employees():
    connect_database()
    try:
        cursor.execute("SELECT id, fullname FROM employees ORDER BY fullname")
        return cursor.fetchall()
    except Exception as e:
        messagebox.showerror('Database Error', f'Error fetching employees: {e}')
        return []

def get_attendance_report(employee_id, date_from, date_to):
    connect_database()
    try:
        if employee_id == "all":
            query = """
                SELECT a.date, e.fullname, a.status, a.checkin, a.checkout
                FROM attendance a
                JOIN employees e ON e.id = a.employee_id
                WHERE a.date BETWEEN %s AND %s
                ORDER BY a.date DESC
            """
            cursor.execute(query, (date_from, date_to))
        else:
            query = """
                SELECT a.date, e.fullname, a.status, a.checkin, a.checkout
                FROM attendance a
                JOIN employees e ON e.id = a.employee_id
                WHERE a.employee_id = %s AND a.date BETWEEN %s AND %s
                ORDER BY a.date DESC
            """
            cursor.execute(query, (employee_id, date_from, date_to))
        return cursor.fetchall()
    except Exception as e:
        messagebox.showerror('Database Error', f'Error fetching attendance: {e}')
        return []
def insert(id,name,phone,role,gender,salary):
    mycursor.execute('INSERT INTO data VALUES (%s,%s,%s,%s,%s,%s)',(id,name,phone,role,gender,salary))
    conn.commit()


def id_exists(id):
    mycursor.execute('SELECT COUNT(*) FROM data WHERE id = %s',id)
    result = mycursor.fetchone()
    return result[0]>0

def fetch_employees():
    mycursor.execute('SELECT * from data')
    result=mycursor.fetchall()
    return result

def update(id,new_name,new_phone,new_role,new_gender,new_salary):
    mycursor.execute('UPDATE data SET name=%s,phone=%s,role=%s,gender=%s,salary=%s WHERE id=%s',(new_name,new_phone,new_role,new_gender,new_salary,id))
    conn.commit()

def create_users_table():
    mycursor.execute('CREATE TABLE IF NOT EXISTS data(username VARCHAR(50) , password VARCHAR(50))')
    conn.commit()

def delete(id):
    mycursor.execute('DELETE FROM data WHERE id = %s',id)
    conn.commit()
def search(option,value):
    mycursor.execute(f'SELECT * FROM data WHERE {option} =%s',value)
    result=mycursor.fetchall()
    return result
def deleteall_records():
    mycursor.execute('TRUNCATE TABLE data')
    conn.commit()

def insert_user(username, password, fullname, dob, gender, email, phone, address, bloodgroup):
    mycursor.execute('INSERT INTO users(username, password, fullname, dob, gender, email, phone, address, bloodgroup)VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)', (username, password, fullname, dob, gender, email, phone, address, bloodgroup))
    conn.commit()

def register_user(username, password, fullname, dob, gender, email, phone, address, blood_group):
    try:
        mycursor.execute('INSERT INTO users (username, password, fullname, dob, gender, email, phone, address, blood_group)VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)', (username, password, fullname, dob, gender, email, phone, address, blood_group))
        conn.commit()
        return True
    except Exception as e:
        messagebox.showerror("Error", f"Failed to register: {e}")
        return False

def login_user(username, password):
    try:
        conn = pymysql.connect(
            host='localhost',
            user='root',
            password='1234',
            database='employee_data'
        )
        cursor = conn.cursor()

        query = "SELECT * FROM users WHERE username=%s AND password=%s"
        cursor.execute(query, (username, password))
        result = cursor.fetchone()
        return result is not None
    except Exception as e:
        messagebox.showerror("Error", f"Database error:\n{e}")
        return False
    finally:
        conn.close()




def get_employee_by_id(emp_id):
    mycursor.execute('SELECT * FROM data WHERE id = %s', (emp_id,))
    return mycursor.fetchone()

def get_attendance_count(emp_id):
    mycursor.execute("SELECT COUNT(*) FROM attendance WHERE username = %s", (emp_id,))
    return mycursor.fetchone()[0]

def get_leave_count(emp_id):
    mycursor.execute("SELECT COUNT(*) FROM leave_requests WHERE username = %s", (emp_id,))
    return mycursor.fetchone()[0]




connect_database()