from customtkinter import *
from tkinter import messagebox
import subprocess
import sys

from attendance_report import attendance_report_window


# your attendance report file

def dashboard_window(parent_window):
    set_appearance_mode("light")
    set_default_color_theme("blue")

    window = CTkToplevel(parent_window)
    window.title("Admin Dashboard")
    window.geometry("980x620+100+100")
    window.transient(parent_window)
    window.grab_set()
    window.focus_force()
    window.resizable(False, False)
    window.configure(fg_color="#f5f6fa")

    # === Sidebar ===
    sidebar = CTkFrame(window, width=200, fg_color="#1e293b", corner_radius=0)
    sidebar.pack(side="left", fill="y")

    CTkLabel(sidebar, text="Admin Panel", font=("Arial", 22, "bold"), text_color="white").pack(pady=20)


    def toggle_mode():
        current = get_appearance_mode()
        if current == "Light":
            set_appearance_mode("Dark")
        else:
            set_appearance_mode("Light")
    mode_switch = CTkSwitch(sidebar, text="🌙 Dark Mode", command=toggle_mode)
    mode_switch.pack(pady=15)

    # === Button functions ===
    def open_employee():
        window.destroy()
        subprocess.Popen([sys.executable, "ems.py"])

    def open_settings():
        messagebox.showinfo("Settings", "Settings Section (Coming soon!)")

    def open_attendance_report():
        attendance_report_window(window)

    def logout():
        window.destroy()
        subprocess.Popen([sys.executable, "login.py"])

    # === Sidebar buttons ===
    buttons_info = [
        ("Employee", open_employee),
        ("Attendance Report", open_attendance_report),
        ("Settings", open_settings),
        ("Logout", logout)
    ]
    for txt, cmd in buttons_info:
        CTkButton(sidebar, text=txt, command=cmd, width=180, height=40,
                  fg_color="#3b82f6", hover_color="#2563eb").pack(pady=10)


    main_frame = CTkFrame(window, fg_color="#f5f6fa")
    main_frame.pack(side="left", fill="both", expand=True)

    header_label = CTkLabel(main_frame, text="Welcome, Admin!", font=("Arial", 24, "bold"), text_color="#1e293b")
    header_label.pack(pady=25)

    # Example cards
    cards_frame = CTkFrame(main_frame, fg_color="#f5f6fa")
    cards_frame.pack(pady=20, padx=30, fill="x")

    card_data = [
        ("Total Employees", "25", "#fde68a"),
        ("Attendance Today", "20", "#bbf7d0"),
        ("Pending Leaves", "3", "#bae6fd"),
        ("Projects Active", "5", "#fbcfe8")
    ]

    for title, value, color in card_data:
        card = CTkFrame(cards_frame, fg_color="white", width=220, height=180, corner_radius=15)
        CTkLabel(card, text=title, font=("Arial", 14)).pack(pady=(20,10))
        CTkLabel(card, text=value, font=("Arial", 34, "bold")).pack(pady=5)
        card.pack(side="left", padx=20, pady=10, expand=True, fill="both")


    log_frame = CTkFrame(main_frame, fg_color="white", corner_radius=8)
    log_frame.pack(pady=25, padx=30, fill="both", expand=True)
