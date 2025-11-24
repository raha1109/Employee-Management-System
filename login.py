
from PIL import Image
from customtkinter import *
import subprocess
import sys
import database
from tkinter import messagebox


def validate_login(username, password):
    """Core login logic (testable without GUI)."""
    if not username or not password:
        return "empty"

    if username == "admin" and password == "1234":
        return "admin"

    elif database.login_user(username, password):
        return "employee"

    else:
        return "invalid"

def login_window():


    database.connect_database()




def login():

    username = usernameEntry.get().strip()
    password = passwordEntry.get().strip()

    if not username  or not password :
        messagebox.showerror('Error','All fileds are required')
        return
    if username == "admin" and password == "1234":
        messagebox.showinfo('Success', 'Admin Login Successful')
        root.withdraw()
        import Admin_Dashboard
        Admin_Dashboard.dashboard_window(root)
        # You can pass role info if needed later
        return

    elif database.login_user(username, password):
        messagebox.showinfo('Success','Login Successful')
        root.withdraw()
        import Employee_Dashboard
        Employee_Dashboard.open_dashboard(root,username)

        return

    else:
        messagebox.showerror('Error','Wrong username or password')

def register():
    root.destroy()
    subprocess.Popen([sys.executable, "register.py"])

root=CTk()
root.geometry('930x478+100+100')
root.resizable(0,0)
root.title('login page')
image=CTkImage (Image.open('img.png'),size=(930,478))
imageLabel=CTkLabel(root,image=image,text='')
imageLabel.place(x=0,y=0)
headinglabel=CTkLabel(root,text='Employee Management System',bg_color='#FFFFFF',font=('Goudy Old Style',20,'bold'),text_color='dark blue')
headinglabel.place(x=20,y=100)




usernameEntry=CTkEntry(root,placeholder_text='Enter Your Username',width=180)
usernameEntry.place(x=50,y=150)

passwordEntry=CTkEntry(root,placeholder_text='Enter Your Password',width=180,show='*')
passwordEntry.place(x=50,y=200)



loginButton=CTkButton(root,text='Login',cursor='hand2',command=login)
loginButton.place(x=70,y=250)

registerButton = CTkButton(root, text="Register", cursor="hand2", command=register)
registerButton.place(x=70,y=285)

root.mainloop()


