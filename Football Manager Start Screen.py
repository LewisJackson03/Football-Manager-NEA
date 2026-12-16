import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox
import json
import os


user_file= "user.json"
def load_users():
    if os.path.exists(user_file):
        with open (user_file, 'r') as f:
            return json.load(f)
    return{}

def save_users(users):
        with open(user_file, 'w') as f:
            json.dump(users, f, indent=4)

def create_account():
    email = email_entry2.get()
    password = password_entry2.get()
    if email == "" or password == "":
        messagebox.showerror("Error", "Please fill in email and password")
        return
    users = load_users()
    if email in users:
        messagebox.showerror("Error", "Email has already been used")
        return 2
    users[email] = {
        "email": email,
        "password": password
    }
    save_users(users)
    messagebox.showinfo("Success", "Account created")
    email_entry2.delete(0, tk.END)
    password_entry2.delete(0, tk.END)


def login():
    email = email_entry.get()
    password = password_entry.get()
    if email == "" or password == "":
        messagebox.showerror("Error", "Please enter an email and password")
        return
    users = load_users()

    if email in users:
        if users[email]["password"] == password:
            messagebox.showinfo("logged in", "Login successful")
            email_entry.delete(0, tk.END)
            password_entry.delete(0, tk.END)
            return
        else:
            messagebox.showerror("Error", "Incorrect Password")
    else:
        messagebox.showerror("Error", "Account with email doesn't exist")

 
def register():
    if create_account() !=2:
        show_page(team_select_page)

root = tk.Tk()
root.title("Football Manager")
root.geometry("1960x1080")
root.configure(bg="#10002B")


screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

start_page =tk.Frame(root)
image = Image.open("stadium2.png")
image = image.resize((screen_width, screen_height))
background_image = ImageTk.PhotoImage(image)
background = tk.Label(start_page, image=background_image)
background.place(x=0, y=0, relwidth=1, relheight=1)
background.lower()

account_page = tk.Frame(root,bg="#180B6D")
login_page = tk.Frame(root,bg="#180B6D")
register_page = tk.Frame(root,bg="#180B6D")

team_select_page = tk.Frame(root)
image2 = Image.open("TeamSelectBackground.png")
image2 = image2.resize((screen_width, screen_height))
background_image2 = ImageTk.PhotoImage(image2)
background2 = tk.Label(team_select_page, image=background_image2)
background2.place(x=0, y=0, relwidth=1, relheight=1, )
background2.lower()

def show_page(page):
    start_page.place_forget()
    account_page.place_forget()
    login_page.place_forget()
    register_page.place_forget()
    page.place (x=0., y =0., relwidth = 1, relheight=1)
    page.lift()

title = tk.Label(
    start_page,
    text="Football Manager",
    font=("Tahoma", 75, "bold"),
    bg="#180B6D",
    fg="white"
)
title.place(relx=0.5, rely=0.30, anchor="center")

subtitle = tk.Label(
    start_page,
    text="The Pitch Is Yours, Make History",
    font=("New Times Roman", 12, "bold"),
    bg="#180B6D",
    fg="#C77DFF"
)
subtitle.place(relx=0.5, rely=0.39, anchor="center")

button = tk.Button(
    start_page,
    text="Start Game",
    font=("Tahoma", 14),
    bg="#180080",
    fg="white",
    command=lambda: show_page(account_page)
)
button.place(relx=0.5, rely=0.55, anchor="center")

welcome = tk.Label(
    account_page,
    text="Welcome to Football Manager",
    font=("Tahoma", 27, "bold"),
    bg="#180B6D",
    fg="white"
).place(relx=0.5, rely=0.25, anchor="center")


account_subtitle = tk.Label(
    account_page,
    text= "select an option to continue",
    font = ("Tahoma", 12),
    bg="#180B6D",
    fg="white"
).place(relx=0.5, rely=0.3, anchor="center")

login_button = tk.Button(
    account_page,
    text=("Log In"),
    font=("Tahoma", 14),
    width = 20,
    bg="#180B6D",
    fg="white",
    command=lambda: show_page(login_page)
).place(relx=0.5, rely=0.4, anchor="center")

register_button = tk.Button(
    account_page,
    text="Create Account",
    font=("Tahoma", 14),
    width=18,
    bg="#180080",
    fg="white",
    command=lambda: show_page(register_page)
).place(relx=0.5, rely=0.5, anchor="center")

back_button = tk.Button(
    account_page,
    text="Back",
    font =("Tahoma", 14),
    bg="#180080",
    fg="white",
    command=lambda: show_page(start_page)
).place(relx=0.5, rely=0.6, anchor="center")


tk.Label(
    login_page,
    text="Log in",
    font =("Tahoma", 27, "bold"),
    bg="#180B6D",
    fg = "white"
).place(relx=0.5, rely=0.25, anchor ="center")

tk.Label(
    login_page,
    text= "Email",
    bg="#180B6D",
    fg="white"
).place (relx=0.5, rely=0.35, anchor ="center")

email_entry = tk.Entry(
    login_page,
    font=("Tahoma", 14),
    width=25,
    show=""
)
email_entry.place(relx=0.5, rely=0.4, anchor = "center")


tk.Label(
    login_page,
    text="Password",
    bg="#180B6D",
    fg="white"
).place(relx=0.5, rely=0.5, anchor ="center")

password_entry = tk.Entry(
    login_page,
    font=("Tahoma", 14),
    width=25,
    show="*"
)
password_entry.place(relx=0.5, rely=0.55, anchor = "center")

tk.Button(
    login_page,
    text="Log In",
    font=("Tahoma", 12),
    bg="#180B6D",
    fg="white",
    command = login
).place(relx=0.5, rely=0.6, anchor ="center")


tk.Button(
    login_page,
    text="back",
    bg="#180B6D",
    fg="white",
    command=lambda: show_page(account_page)
).place(relx=0.5, rely=0.7, anchor ="center")

register_page = tk.Frame(root, bg="#180B6D")

tk.Label(
    register_page,
    text="Create Account",
    font=("Tahoma", 27, "bold"),
     bg="#180B6D",
    fg="white"
).place(relx=0.5, rely=0.25, anchor ="center")

tk.Label(
    register_page,
    text="Email",
     bg="#180B6D",
    fg="white"
).place (relx=0.5, rely=0.35, anchor ="center")

email_entry2 = tk.Entry(
    register_page,
    font=("Tahoma", 14),
    width=25,
    show=""
)
email_entry2.place(relx=0.5, rely=0.4, anchor = "center")

tk.Label(
    register_page,
    text="Password",
     bg="#180B6D",
    fg="white"
).place(relx=0.5, rely=0.5, anchor ="center")

password_entry2 = tk.Entry(
    register_page,
    font=("Tahoma", 14),
    width=25,
    show="*"
)
password_entry2.place(relx=0.5, rely=0.55, anchor = "center")

tk.Button(
    register_page,
    text="Create Account",
    font=("Tahomba", 12),
     bg="#180B6D",
    fg="white",
    command = register
).place(relx=0.5, rely=0.65, anchor = "center")

tk.Button(
    register_page,
    text="Back",
     bg="#180B6D",
    fg="white",
    command=lambda:show_page(account_page)
).place(relx=0.5, rely=0.7, anchor ="center")
show_page(start_page)
root.mainloop()
