from customtkinter import *
import Employee_Dashboard
import Admin_Dashboard

def department_window(root):
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Department Management")
    root.geometry("'980x620+100+100'")
    set_appearance_mode("light")

    CTkLabel(root, text="Department Section", font=("Arial", 20, "bold"), text_color="#1E3A8A").pack(pady=20)

    def back_to_dashboard():
        Admin_Dashboard.dashboard_window(root)


    CTkButton(root, text="Back to Dashboard", command=back_to_dashboard, fg_color="#1E3A8A", hover_color="#2563EB").pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    department_window()
