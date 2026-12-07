import tkinter as tk
from PIL import Image, ImageTk


root = tk.Tk()

image = Image.open("stadium2.png")
image = image.resize((800, 500))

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


root.mainloop()

