from customtkinter import *
from tkinter import messagebox
import pymysql
from datetime import datetime

def attendance_window(parent, employee_name, emp_id):
    try:
        window = CTkToplevel(parent)
        window.title(f"Attendance - {employee_name}")
        window.geometry("980x620+100+100")
        window.configure(fg_color="#fef9c3")
        window.grab_set()
        window.focus_force()

        CTkLabel(
            window,
            text=f"📝 Mark Attendance - {employee_name} (ID: {emp_id})",
            font=("Arial", 20, "bold"),
            text_color="#0f172a"
        ).pack(pady=20)

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        CTkLabel(window, text=f"Current Time: {now}", font=("Arial", 14)).pack(pady=10)

        def submit_attendance():
            try:
                conn = pymysql.connect(host='localhost', user='root', password='1234', database="employee_data")
                cursor = conn.cursor()

                # Insert with employee_id
                cursor.execute(
                    "INSERT INTO attendance (employee_id, employee_name, status, attendance_date) VALUES (%s, %s, %s, CURDATE())",
                    (emp_id, employee_name, 'Present')
                )
                conn.commit()
                conn.close()

                messagebox.showinfo("Success", "Attendance marked successfully!")
                window.destroy()
            except pymysql.Error as e:
                messagebox.showerror("Database Error", f"Failed to mark attendance: {e}")

        CTkButton(window, text="Mark Attendance", command=submit_attendance, width=200, height=40).pack(pady=20)
        CTkButton(window, text="Back", fg_color="#1E3A8A", command=window.destroy, width=200, height=40).pack(pady=10)

    except Exception as e:
        messagebox.showerror("Error", f"Failed to open attendance window: {e}")
