from customtkinter import *
from tkcalendar import DateEntry
from tkinter import messagebox
import pymysql
def leave_window(parent, employee_name, username, emp_id):
    try:
        window = CTkToplevel(parent)
        window.title("Leave Application")
        window.geometry("980x620+100+100")
        window.configure(fg_color="#fef9c3")
        window.grab_set()
        window.focus_force()

        CTkLabel(
            window,
            text=f"🌴 Leave Application - {employee_name} (ID: {emp_id})",
            font=("Arial", 24, "bold"),
            text_color="#0f172a"
        ).pack(pady=20)

        form_frame = CTkFrame(window, corner_radius=10, fg_color="white")
        form_frame.pack(pady=10, padx=20, fill="x")

        # Leave Type
        CTkLabel(form_frame, text="Leave Type:", font=("Arial", 14)).grid(row=0, column=0, padx=10, pady=10)
        leave_type = CTkComboBox(form_frame, values=["Sick Leave", "Casual Leave", "Paid Leave"])
        leave_type.set("Sick Leave")
        leave_type.grid(row=0, column=1, padx=10, pady=10)

        # From Date
        CTkLabel(form_frame, text="From Date:", font=("Arial", 14)).grid(row=1, column=0, padx=10, pady=10)
        from_date = DateEntry(form_frame)
        from_date.grid(row=1, column=1, padx=10, pady=10)

        # To Date
        CTkLabel(form_frame, text="To Date:", font=("Arial", 14)).grid(row=2, column=0, padx=10, pady=10)
        to_date = DateEntry(form_frame)
        to_date.grid(row=2, column=1, padx=10, pady=10)

        # Reason
        CTkLabel(form_frame, text="Reason:", font=("Arial", 14)).grid(row=3, column=0, padx=10, pady=10)
        reason_entry = CTkEntry(form_frame, placeholder_text="Enter reason for leave")
        reason_entry.grid(row=3, column=1, padx=10, pady=10)

        # Submit Function
        def submit_leave():
            leave_type_val = leave_type.get()
            from_val = from_date.get_date()
            to_val = to_date.get_date()
            reason_val = reason_entry.get()

            if not reason_val.strip():
                messagebox.showwarning("Warning", "Please enter a reason for leave.")
                return

            try:
                conn = pymysql.connect(host='localhost', user='root', password='1234', database="employee_data")
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO leaves (employee_id, employee_name, leave_type, from_date, to_date, reason) "
                    "VALUES (%s, %s, %s, %s, %s, %s)",
                    (emp_id, employee_name, leave_type_val, from_val, to_val, reason_val)
                )
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Leave application submitted successfully!")
                window.destroy()
            except pymysql.Error as e:
                messagebox.showerror("Database Error", f"Failed to submit leave: {e}")

        CTkButton(window, text="Submit Leave", command=submit_leave).pack(pady=20)
        CTkButton(window, text="Back", fg_color="#1E3A8A", command=window.destroy).pack(pady=10)

    except Exception as e:
        messagebox.showerror("Error", f"Failed to open leave window: {e}")
