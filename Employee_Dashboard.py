
import subprocess
import sys
import pymysql
from PIL import Image

from customtkinter import *
from tkinter import ttk, messagebox
import customtkinter as ctk

import attendance
import leave


def show_dashboard():
    messagebox.showinfo("Dashboard", "This is your dashboard section.")

def open_dashboard(parent,employee_name):
    set_appearance_mode("light")  # options: "light" or "dark"
    set_default_color_theme("blue")

    conn = pymysql.connect(host='localhost', user='root', password='1234', database='employee_data')
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=%s", (employee_name,))
    result = cur.fetchone()
    emp_id = result[0] if result else "N/A"
    conn.close()

    window = CTkToplevel(parent)
    window.title(f"Employee Dashboard - {employee_name}")
    window.geometry('980x620+100+100')
    window.transient(parent)
    window.grab_set()
    window.focus_force()
    window.resizable(False, False)
    window.configure(fg_color="#f5f6fa")  # light background

    # === Header Section ===
    sidebar = CTkFrame(window, width=200, fg_color="#1e293b", corner_radius=0)
    sidebar.pack(side="left", fill="y")

    CTkLabel(
        sidebar,
        text=f"Welcome, {employee_name}!",
        font=("Arial", 22, "bold"),
        text_color="white"
    ).pack(pady=20)

    def toggle_mode():
        current = get_appearance_mode()
        if current == "Light":
            set_appearance_mode("Dark")
        else:
            set_appearance_mode("Light")

    mode_switch = CTkSwitch(sidebar, text="🌙 Dark Mode", command=toggle_mode)
    mode_switch.pack(pady=15)




    # --- View Profile Button ---
    def view_profile():
        view_profile_window = CTkToplevel(window)
        view_profile_window.title("View Profile")
        view_profile_window.geometry("980x620+100+100")

        view_profile_window.transient(window)
        view_profile_window.grab_set()
        view_profile_window.focus_force()
        view_profile_window.configure(fg_color="#e0f7fa")

        # Title
        CTkLabel(
            view_profile_window,
            text="👤 Employee Profile",
            font=("Segoe UI", 24, "bold"),
            text_color="#0f172a"
        ).pack(pady=(10, 20))

        # Profile Frame
        profile_frame = ctk.CTkFrame(view_profile_window, fg_color="white", corner_radius=20)
        profile_frame.pack(padx=40, pady=20, fill="both", expand=True)

        # --- Connect Database ---
        conn = pymysql.connect(host='localhost', user='root', password='1234', database='employee_data')
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=%s", (employee_name,))
        result = cur.fetchone()

        if result:
            # fields dictionary for labels
            fields = {
                "🆔 ID": result[0],
                "👤 Username": result[1],
                "🔒 Password": result[2],
                "📛 Full Name": result[3],
                "🎂 DOB": result[4],
                "🚻 Gender": result[5],
                "📧 Email": result[6],
            }

            # make rows
            for i, (field, value) in enumerate(fields.items()):
                label_key = ctk.CTkLabel(
                    profile_frame,
                    text=f"{field}:",
                    font=("Arial", 16, "bold"),
                    text_color="#0f172a"
                )
                label_key.grid(row=i, column=0, sticky="w", padx=(40, 15), pady=10)

                label_value = ctk.CTkLabel(
                    profile_frame,
                    text=value,
                    font=("Arial", 16),
                    text_color="#334155"
                )
                label_value.grid(row=i, column=1, sticky="w", padx=(10, 40), pady=10)

            profile_frame.grid_columnconfigure(0, weight=0)
            profile_frame.grid_columnconfigure(1, weight=1)
        else:
            CTkLabel(
                profile_frame,
                text="⚠️ No profile found.",
                font=("Arial", 14, "italic"),
                text_color="#dc2626"
            ).pack(pady=30)

        conn.close()

    def open_attendance():
        attendance.attendance_window(window, employee_name, emp_id)

    def open_leave_window():
        leave.leave_window(window, employee_name,"dummy_username", emp_id)

    def logout():
        try:
                # delay destroy slightly so animations finish
                window.after(200, lambda: (
                    window.destroy(),
                    subprocess.Popen([sys.executable, "login.py"])
                ))
        except:
                pass  # ignore harmless animation errors

    buttons_info = [
        ("Dashboard", show_dashboard),
        ("View Profile", view_profile),
        ("Attendance", open_attendance),
        ("Leave", open_leave_window),
        ("Logout", logout)
    ]
    for txt, cmd in buttons_info:
        CTkButton(sidebar, text=txt, command=cmd, width=180, height=40,
                  fg_color="#3b82f6", hover_color="#2563eb").pack(pady=10)

    # Main content frame
    main_frame = CTkFrame(window, fg_color="#f5f6fa")
    main_frame.pack(side="left", fill="both", expand=True)

    # Header inside main content
    header_bar  = CTkLabel(main_frame, text=f"Welcome, {employee_name}!", font=("Arial", 24, "bold"),
                      text_color="#1e293b")
    header_bar.pack(pady=25)

    # Cards frame
    cards_frame = CTkFrame(main_frame, fg_color="#f5f6fa")
    cards_frame.pack(pady=20, padx=30, fill="x")

    # Example cards
    def on_enter(e, frame):
        frame.configure(fg_color="#e0f2fe")

    def on_leave(e, frame, color):
        frame.configure(fg_color=color)

    card_data =[
        ("Total Hours", "160","#fde68a"),
        ("Leaves Taken", "2","#bbf7d0"),
        ("Projects", "5","#bae6fd"),
        ("Holidays", "4","#fbcfe8")]
    for title, value, color in card_data:
        card = CTkFrame(cards_frame, fg_color="white", width=220, height=180, corner_radius=15)
        CTkLabel(card, text=title, font=("Arial", 14)).pack(pady=(20,10))
        CTkLabel(card, text=value, font=("Arial", 34, "bold")).pack(pady=5)
        card.pack(side="left", padx=20,pady=10,expand=True, fill="both")

        card.bind("<Enter>", lambda e, f=card: on_enter(e, f))
        card.bind("<Leave>", lambda e, f=card, c=color: on_leave(e, f, c))

    # Then maybe table or log area
    log_frame = CTkFrame(main_frame, fg_color="white", corner_radius=8)
    log_frame.pack(pady=25, padx=30, fill="both", expand=True)









