
import tkinter as tk
from tkinter import messagebox

def show_selected_option():
    selected_option = radio_var.get()
    message = f"Option ({selected_option}) is selected"
    messagebox.showinfo("Selected Option", message)

root = tk.Tk()
root.title("Personal Information")

info_frame = tk.Frame(root)
info_frame.pack()

tk.Label(info_frame, text="Họ tên:").grid(row=0, column=0)
name_entry = tk.Entry(info_frame)
name_entry.grid(row=0, column=1)

tk.Label(info_frame, text="Ngày tháng năm sinh:").grid(row=1, column=0)
dob_entry = tk.Entry(info_frame)
dob_entry.grid(row=1, column=1)

tk.Label(info_frame, text="MSSV:").grid(row=2, column=0)
mssv_entry = tk.Entry(info_frame)
mssv_entry.grid(row=2, column=1)

tk.Label(info_frame, text="Ngành học:").grid(row=3, column=0)
major_entry = tk.Entry(info_frame)
major_entry.grid(row=3, column=1)

radio_var = tk.StringVar()
radio_var.set("first")

tk.Radiobutton(root, text="First", variable=radio_var, value="first").pack(side="left")
tk.Radiobutton(root, text="Second", variable=radio_var, value="second").pack(side="left")
tk.Radiobutton(root, text="Third", variable=radio_var, value="third").pack(side="left")

click_me_button = tk.Button(root, text="Click Me", command=show_selected_option)
click_me_button.pack()

root.mainloop()
