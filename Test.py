import tkinter as tk
from PIL import Image, ImageTk


root = tk.Tk()

image = Image.open("stadium2.png")
image = image.resize((800, 400))

# Convert image
background_image = ImageTk.PhotoImage(image)

# Display background
background = tk.Label(root, image=background_image)
background.place(x=0, y=0, relwidth=1, relheight=1)



root.title("Football Manager")
root.geometry("800x500")
root.configure(bg="#10002B")

title = tk.Label(
    root,
    text="Football Manager",
    font=("Tahoma", 30, "bold"),
    bg="#180B6D",
    fg="white"
)
title.place(relx=0.5, rely=0.30, anchor="center")

subtitle = tk.Label(
    root,
    text="The Pitch Is Yours, Make History",
    font=("New Times Roman", 12, "bold"),
    bg="#180B6D",
    fg="#C77DFF"
)
subtitle.place(relx=0.5, rely=0.39, anchor="center")



button = tk.Button(
    root,
    text="Start Game",
    font=("Tahoma", 14),
    bg="#180080",
    fg="#FFFFFF",
    activebackground="#7B2CBF",
    activeforeground="#180080"
)
button.place(relx=0.5, rely=0.55, anchor="center")

start_page = tk.Frame(root, bg="#180B6D")
account_page = tk.Frame(root, bg="#180B6D")

def show_page(page):
    start_page.place_forget()
    account_page.place_forget()
    login_page.place_forget()
    register_page.place_forget()

    page.place(relx=0.5, rely=0.5, anchor="center")
    page.lift()


# -------------------------
# START PAGE
# -------------------------

title = tk.Label(
    start_page,
    text="Football Manager",
    font=("Tahoma", 30, "bold"),
    bg="#180B6D",
    fg="white"
)
title.pack(pady=(35, 10))

subtitle = tk.Label(
    start_page,
    text="The Pitch Is Yours, Make History",
    font=("Times New Roman", 12, "bold"),
    bg="#180B6D",
    fg="#C77DFF"
)
subtitle.pack(pady=10)

button = tk.Button(
    start_page,
    text="Start Game",
    font=("Tahoma", 14),
    bg="#180080",
    fg="white",
    activebackground="#7B2CBF",
    activeforeground="#180080",
    command=lambda: show_page(account_page)
)
button.pack(pady=30)


# -------------------------
# ACCOUNT PAGE
# -------------------------

welcome = tk.Label(
    account_page,
    text="Welcome Manager",
    font=("Tahoma", 27, "bold"),
    bg="#180B6D",
    fg="white"
)
welcome.pack(pady=(35, 10))

account_subtitle = tk.Label(
    account_page,
    text="Ready to build your legacy?",
    font=("Tahoma", 12),
    bg="#180B6D",
    fg="#C77DFF"
)
account_subtitle.pack(pady=10)


login_button = tk.Button(
    account_page,
    text="Log In",
    font=("Tahoma", 14),
    width=18,
    bg="#180080",
    fg="white",
    command=lambda: show_page(login_page)
)
login_button.pack(pady=15)


register_button = tk.Button(
    account_page,
    text="Create Account",
    font=("Tahoma", 14),
    width=18,
    bg="#180080",
    fg="white",
    command=lambda: show_page(register_page)
)
register_button.pack(pady=10)


back_button = tk.Button(
    account_page,
    text="Back",
    font=("Tahoma", 10),
    bg="#7B2CBF",
    fg="white",
    command=lambda: show_page(start_page)
)
back_button.pack(pady=15)


# -------------------------
# LOGIN PAGE
# -------------------------

login_page = tk.Frame(root, bg="#180B6D")

tk.Label(
    login_page,
    text="Log In",
    font=("Tahoma", 27, "bold"),
    bg="#180B6D",
    fg="white"
).pack(pady=20)

tk.Label(
    login_page,
    text="Email Address",
    bg="#180B6D",
    fg="white"
).pack()

login_email = tk.Entry(login_page, font=("Tahoma", 13))
login_email.pack(pady=8)

tk.Label(
    login_page,
    text="Password",
    bg="#180B6D",
    fg="white"
).pack()

login_password = tk.Entry(login_page, font=("Tahoma", 13), show="*")
login_password.pack(pady=8)

tk.Button(
    login_page,
    text="Log In",
    font=("Tahoma", 12),
    bg="#180080",
    fg="white"
).pack(pady=15)

tk.Button(
    login_page,
    text="Back",
    bg="#7B2CBF",
    fg="white",
    command=lambda: show_page(account_page)
).pack()


# -------------------------
# REGISTER PAGE
# -------------------------

register_page = tk.Frame(root, bg="#180B6D")

"""tk.Label(
    register_page,
    text="Create Account",
    font=("Tahoma", 27, "bold"),
    bg="#180B6D",
    fg="white"
).pack(pady=20)

tk.Label(
    register_page,
    text="Email Address",
    bg="#180B6D",
    fg="white"
).pack()

register_email = tk.Entry(register_page, font=("Tahoma", 13))
register_email.pack(pady=8)

tk.Label(
    register_page,
    text="Password",
    bg="#180B6D",
    fg="white"
).pack()

register_password = tk.Entry(register_page, font=("Tahoma", 13), show="*")
register_password.pack(pady=8)

tk.Button(
    register_page,
    text="Create Account",
    font=("Tahoma", 12),
    bg="#180080",
    fg="white"
).pack(pady=15)

tk.Button(
    register_page,
    text="Back",
    bg="#7B2CBF",
    fg="white",
    command=lambda: show_page(account_page)
).pack()


# Start on homepage
show_page(start_page)"""
root.mainloop()

