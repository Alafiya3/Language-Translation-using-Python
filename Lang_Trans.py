import re
from tkinter import *
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES

# Function to handle translation
def change(text="type", src="English", dest="Hindi"):
    trans = Translator()
    trans1 = trans.translate(text, src=src, dest=dest)
    return trans1.text

# Function to handle translation after registration
def data():
    s = comb_sor.get()
    d = comb_dest.get()
    masg = sor_txt.get(1.0, END)
    textget = change(text=masg, src=s, dest=d)
    dest_txt.delete(1.0, END)
    dest_txt.insert(END, textget)

# Function to open translation window after registration
def open_translation_window():
    register_frame.pack_forget()

    root.geometry("500x700")
    root.config(bg="paleturquoise")

    lab_txt = Label(root, text="Translator", font=("Time New Roman", 40, "bold"))
    lab_txt.place(x=100, y=40, height=50, width=300)

    lab_source = Label(root, text="Source Text", font=("Time New Roman", 20, "bold"), bg='paleturquoise')
    lab_source.place(x=100, y=120, height=20, width=300)

    global sor_txt, comb_sor, comb_dest, dest_txt

    sor_txt = Text(root, font=("Time New Roman", 20), wrap=WORD)
    sor_txt.place(x=10, y=160, height=150, width=480)

    list_text = list(LANGUAGES.values())

    comb_sor = ttk.Combobox(root, value=list_text)
    comb_sor.place(x=10, y=330, height=40, width=150)
    comb_sor.set("English")

    comb_dest = ttk.Combobox(root, value=list_text)
    comb_dest.place(x=330, y=330, height=40, width=150)
    comb_dest.set("English")

    button_change = Button(root, text="Translate", relief=RAISED, command=data)
    button_change.place(x=170, y=330, height=40, width=150)

    lab_dest = Label(root, text="Translated Text", font=("Time New Roman", 20, "bold"), bg='paleturquoise')
    lab_dest.place(x=100, y=390, height=20, width=300)

    dest_txt = Text(root, font=("Time New Roman", 20), wrap=WORD)
    dest_txt.place(x=10, y=430, height=150, width=480)

# Function to validate email
def validate_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email)

# Function to validate registration form and switch to translation window
def register_user():
    user_name = name_var.get()
    user_age = age_var.get()
    user_email = email_var.get()
    user_password = password_var.get()

    # Validation
    if not user_name:
        messagebox.showerror("Error", "Name is required")
    elif not user_age.isdigit() or int(user_age) <= 0:
        messagebox.showerror("Error", "Enter a valid age")
    elif not validate_email(user_email):
        messagebox.showerror("Error", "Enter a valid email address")
    elif not user_password:
        messagebox.showerror("Error", "Password is required")
    else:
        # Write user details to file
        with open("user_details.txt", "a") as file:
            file.write(f"Name: {user_name}, Age: {user_age}, Email: {user_email}, Password: {user_password}\n")
        
        messagebox.showinfo("Success", "Registration Successful")
        
        # Open translation window
        open_translation_window()

# Main window (root)
root = Tk()
root.title("Registration Form")
root.geometry("400x500")

# Registration Frame
register_frame = Frame(root)
register_frame.pack()

name_var = StringVar()
age_var = StringVar()
email_var = StringVar()
password_var = StringVar()

# Registration Form UI
Label(register_frame, text="Register", font=("Time New Roman", 30, "bold")).pack(pady=20)

Label(register_frame, text="Name", font=("Time New Roman", 15)).pack(pady=5)
Entry(register_frame, textvariable=name_var, font=("Time New Roman", 15)).pack(pady=5)

Label(register_frame, text="Age", font=("Time New Roman", 15)).pack(pady=5)
Entry(register_frame, textvariable=age_var, font=("Time New Roman", 15)).pack(pady=5)

Label(register_frame, text="Email", font=("Time New Roman", 15)).pack(pady=5)
Entry(register_frame, textvariable=email_var, font=("Time New Roman", 15)).pack(pady=5)

Label(register_frame, text="Password", font=("Time New Roman", 15)).pack(pady=5)
Entry(register_frame, textvariable=password_var, font=("Time New Roman", 15), show="*").pack(pady=5)

Button(register_frame, text="Register", font=("Time New Roman", 15, "bold"), command=register_user).pack(pady=20)

root.mainloop()
