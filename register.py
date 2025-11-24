import  subprocess
from PIL import Image
from customtkinter import *
import os
import database
from tkinter import messagebox


database.connect_database()
def back_to_login():
    root.destroy()
    subprocess.Popen([sys.executable, "login.py"])




def register_user():
    username = usernameEntry.get()
    password = passwordEntry.get()
    confirm = confirmPasswordEntry.get()
    fullname = fullnameEntry.get()
    dob = dobEntry.get()
    gender = genderVar.get()
    email = emailEntry.get()
    phone = phoneEntry.get()
    address = addressEntry.get()
    blood = bloodGroupVar.get()

    if password != confirm:
        messagebox.showerror("Error", "Passwords do not match")
        return



    try:
        database.insert_user(username, password, fullname, dob, gender, email, phone, address, blood)
        messagebox.showinfo("Success", "User Registered Successfully")
    except Exception as e:
        messagebox.showerror("Error", f"Registration failed: {e}")


def register_page():
    register_window = CTkToplevel()
    register_window.geometry("'930x478+100+100'")
    register_window.resizable(0, 0)
    register_window.title("Register Page")

root = CTk()
root.geometry('930x478+100+100')
root.resizable(0,0)
root.title("Register Page")



image = CTkImage(Image.open("img.png"), size=(930, 478))
imageLabel = CTkLabel(root, image=image, text="")
imageLabel.place(x=0, y=0)

heading = CTkLabel(root, text="Create an Account", font=("Arial", 20, "bold"))
heading.pack(pady=10)

usernameEntry = CTkEntry(root, placeholder_text="Username", width=250)
usernameEntry.place(x=50, y=50)


passwordEntry = CTkEntry(root, placeholder_text="Password", show="*", width=250)
passwordEntry.place(x=50, y=90)


confirmPasswordEntry = CTkEntry(root, placeholder_text="Confirm Password", show="*", width=250)
confirmPasswordEntry.place(x=50, y=120)


fullnameEntry = CTkEntry(root, placeholder_text="Full Name", width=250)
fullnameEntry.place(x=50, y=160)


dobEntry = CTkEntry(root, placeholder_text="Date of Birth (YYYY-MM-DD)", width=250)
dobEntry.place(x=50, y=200)


genderVar = StringVar(value="Select Gender")
genderMenu = CTkOptionMenu(root, variable=genderVar, values=["Male", "Female", "Other"], width=250)
genderMenu.place(x=50, y=240)


emailEntry = CTkEntry(root, placeholder_text="Email Address", width=250)
emailEntry.place(x=50, y=280)


phoneEntry = CTkEntry(root, placeholder_text="Phone Number", width=250)
phoneEntry.place(x=50, y=315)


addressEntry = CTkEntry(root,placeholder_text="Address", width=250)
addressEntry.place(x=50, y=345)


bloodGroupVar = StringVar(value="Select Blood Group")
bloodMenu = CTkOptionMenu(root, variable=bloodGroupVar,
                              values=["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"], width=250)
bloodMenu.place(x=50, y=375)


registerButton = CTkButton(root, text="Register", width=250,command=register_user)
registerButton.place(x=50, y=420)

backButton = CTkButton(root, text="Back to Login", width=150, command=back_to_login)
backButton.place(x=750, y=420)

root.mainloop()

