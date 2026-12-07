import tkinter as tk
root = tk.Tk()


root.title("Football Manager")
root.geometry("800x500")
root.configure(bg="#10002B")

title = tk.Label(
    root,
    text="Football Manager",
    font=("Tahoma", 24, "bold"),
    bg="#10002B",
    fg="white"
)
title.place(relx=0.5, rely=0.30, anchor="center")

subtitle = tk.Label(
    root,
    text="The Pitch Is Yours, Make History",
    font=("New Times Roman", 12, "bold"),
    bg="#10002B",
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


root.mainloop()