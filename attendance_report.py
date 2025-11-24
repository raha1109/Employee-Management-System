from customtkinter import *
import pymysql
from tkinter import messagebox, ttk


class AttendanceLeaveReport:

    def __init__(self, root):
        self.root = root
        self.root.title("Attendance & Leave Report")
        self.root.geometry("980x620+100+100")
        self.root.resizable(False, False)
        self.root.configure(fg_color="#F0F0F0")

        # ---------------- Back Button ----------------
        back_btn = CTkButton(
            self.root,
            text="⬅ Back",
            width=100,
            height=35,
            fg_color="#d9534f",
            hover_color="#c9302c",
            command=self.go_back
        )
        back_btn.pack(pady=10, anchor="w", padx=20)

        # ---------------- Title ----------------
        title = CTkLabel(
            self.root,
            text="Attendance Report",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=10)

        # ---------------- Attendance Frame ----------------
        self.attendance_frame = CTkFrame(
            self.root,
            corner_radius=10,
            fg_color="#EDEDED",
            height=200
        )
        self.attendance_frame.pack(fill="x", padx=20, pady=(10,5))

        att_label = CTkLabel(self.attendance_frame, text="Employee Attendance", font=("Arial", 16, "bold"))
        att_label.pack(pady=5)

        # Treeview for Attendance
        self.attendance_tree = CTkScrollableFrame(self.attendance_frame, fg_color="white", height=180)
        self.attendance_tree.pack(fill="both", padx=10, pady=10, expand=True)

        self.attendance_table = CTkFrame(self.attendance_tree, fg_color="white")
        self.attendance_table.pack(fill="both", expand=True)

        self.attendance_treeview = ttk.Treeview(
            self.attendance_table,
            columns=("id", "employee_id", "employee_name", "attendance_date", "status"),
            show="headings",
            height=6
        )

        # Columns
        headings = ["ID", "Employee ID", "Employee Name", "Attendance Date", "Status"]
        for col, text in zip(self.attendance_treeview["columns"], headings):
            self.attendance_treeview.heading(col, text=text)
            self.attendance_treeview.column(col, width=140)

        # Scrollbars
        scroll_y = ttk.Scrollbar(self.attendance_table, orient="vertical", command=self.attendance_treeview.yview)
        scroll_x = ttk.Scrollbar(self.attendance_table, orient="horizontal", command=self.attendance_treeview.xview)
        self.attendance_treeview.configure(yscroll=scroll_y.set, xscroll=scroll_x.set)

        self.attendance_treeview.pack(fill="both", expand=True, side="left")
        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")

        # ---------------- Leave Frame ----------------
        self.leave_frame = CTkFrame(
            self.root,
            corner_radius=10,
            fg_color="#EDEDED",
            height=200
        )
        self.leave_frame.pack(fill="x", padx=20, pady=(5,20))

        leave_label = CTkLabel(self.leave_frame, text="Employee Leaves", font=("Arial", 16, "bold"))
        leave_label.pack(pady=5)

        # Treeview for Leaves
        self.leave_tree_frame = CTkScrollableFrame(self.leave_frame, fg_color="white", height=180)
        self.leave_tree_frame.pack(fill="both", padx=10, pady=10, expand=True)

        self.leave_table = CTkFrame(self.leave_tree_frame, fg_color="white")
        self.leave_table.pack(fill="both", expand=True)

        self.leave_treeview = ttk.Treeview(
            self.leave_table,
            columns=("id", "employee_id", "employee_name", "leave_type", "from_date", "to_date", "reason"),
            show="headings",
            height=6
        )

        leave_headings = ["ID", "Employee ID", "Employee Name", "Leave Type", "From Date", "To Date", "Reason"]
        for col, text in zip(self.leave_treeview["columns"], leave_headings):
            self.leave_treeview.heading(col, text=text)
            self.leave_treeview.column(col, width=140)

        # Scrollbars
        scroll_y2 = ttk.Scrollbar(self.leave_table, orient="vertical", command=self.leave_treeview.yview)
        scroll_x2 = ttk.Scrollbar(self.leave_table, orient="horizontal", command=self.leave_treeview.xview)
        self.leave_treeview.configure(yscroll=scroll_y2.set, xscroll=scroll_x2.set)

        self.leave_treeview.pack(fill="both", expand=True, side="left")
        scroll_y2.pack(side="right", fill="y")
        scroll_x2.pack(side="bottom", fill="x")

        # ---------------- Load Data ----------------
        self.load_attendance()
        self.load_leaves()

    # ---------------- Back Button Function ----------------
    def go_back(self):
        self.root.destroy()

    # ---------------- Load Attendance Data ----------------
    def load_attendance(self):
        try:
            conn = pymysql.connect(host='localhost', user='root', password='1234', database="employee_data")
            cursor = conn.cursor()
            cursor.execute("SELECT id, employee_id, employee_name, attendance_date, status FROM attendance ORDER BY attendance_date DESC")
            rows = cursor.fetchall()

            # Clear previous rows
            for item in self.attendance_treeview.get_children():
                self.attendance_treeview.delete(item)

            # Insert rows
            for row in rows:
                self.attendance_treeview.insert("", "end", values=row)

            cursor.close()
            conn.close()
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to load attendance data:\n{e}")

    # ---------------- Load Leave Data ----------------
    def load_leaves(self):
        try:
            conn = pymysql.connect(host='localhost', user='root', password='1234', database="employee_data")
            cursor = conn.cursor()
            cursor.execute("SELECT id, employee_id, employee_name, leave_type, from_date, to_date, reason FROM leaves ORDER BY from_date DESC")
            rows = cursor.fetchall()

            # Clear previous rows
            for item in self.leave_treeview.get_children():
                self.leave_treeview.delete(item)

            # Insert rows
            for row in rows:
                self.leave_treeview.insert("", "end", values=row)

            cursor.close()
            conn.close()
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to load leave data:\n{e}")


# ---------------- Function to call from Admin Dashboard ----------------
def attendance_report_window(parent_window):
    win = CTkToplevel(parent_window)
    win.transient(parent_window)  # Attach to parent
    win.focus_force()             # Focus window
    win.lift()                     # Bring to front
    AttendanceLeaveReport(win)
