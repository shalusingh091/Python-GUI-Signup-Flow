
import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title("Mobile App Signup Flow")
root.geometry("400x500")
root.configure(bg="#f4f4f4")

generated_otp = ""

def go_to_signup():
    welcome_frame.pack_forget()
    signup_frame.pack()

def validate_signup():
    name = name_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    confirm_password = confirm_entry.get()

    if name == "" or email == "" or password == "" or confirm_password == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    if password != confirm_password:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    if len(password) < 6:
        messagebox.showerror("Error", "Password must be at least 6 characters!")
        return

    global generated_otp
    generated_otp = str(random.randint(1000, 9999))

    messagebox.showinfo("OTP Sent", f"Your OTP is {generated_otp}")
    signup_frame.pack_forget()
    otp_frame.pack()

def verify_otp():
    entered_otp = otp_entry.get()

    if entered_otp == generated_otp:
        otp_frame.pack_forget()
        success_label.config(text=f"Welcome, {name_entry.get()}!\nAccount Created Successfully 🎉")
        success_frame.pack()
    else:
        messagebox.showerror("Error", "Invalid OTP!")

welcome_frame = tk.Frame(root, bg="#f4f4f4")
welcome_frame.pack()

tk.Label(welcome_frame, text="Welcome to MyApp", font=("Arial", 18), bg="#f4f4f4").pack(pady=50)
tk.Button(welcome_frame, text="Sign Up", command=go_to_signup, width=20).pack()

signup_frame = tk.Frame(root, bg="#f4f4f4")

tk.Label(signup_frame, text="Create Account", font=("Arial", 16), bg="#f4f4f4").pack(pady=20)

name_entry = tk.Entry(signup_frame, width=30)
name_entry.pack(pady=5)

email_entry = tk.Entry(signup_frame, width=30)
email_entry.pack(pady=5)

password_entry = tk.Entry(signup_frame, width=30, show="*")
password_entry.pack(pady=5)

confirm_entry = tk.Entry(signup_frame, width=30, show="*")
confirm_entry.pack(pady=5)

tk.Button(signup_frame, text="Register", command=validate_signup, width=20).pack(pady=20)

otp_frame = tk.Frame(root, bg="#f4f4f4")

tk.Label(otp_frame, text="Enter OTP", font=("Arial", 16), bg="#f4f4f4").pack(pady=20)

otp_entry = tk.Entry(otp_frame, width=20)
otp_entry.pack(pady=10)

tk.Button(otp_frame, text="Verify", command=verify_otp, width=20).pack(pady=20)

success_frame = tk.Frame(root, bg="#f4f4f4")

success_label = tk.Label(success_frame, text="", font=("Arial", 14), bg="#f4f4f4")
success_label.pack(pady=100)

root.mainloop()
