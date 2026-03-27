import tkinter as tk
from datetime import datetime

def calculate_age():
    try:
        dob = entry.get()
        birth_date = datetime.strptime(dob, "%d/%m/%Y")
        today = datetime.today()

        age = today.year - birth_date.year
        
        # Adjust if birthday not yet occurred this year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        result_label.config(text=f"Your Age is: {age} years")

    except:
        result_label.config(text="Invalid Date Format! Use DD/MM/YYYY")


# Create window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x200")

# Title label
title_label = tk.Label(root, text="Age Calculator", font=("Arial", 16))
title_label.pack(pady=10)

# Entry label
label = tk.Label(root, text="Enter DOB (DD/MM/YYYY):")
label.pack()

# Entry box
entry = tk.Entry(root)
entry.pack(pady=5)

# Button
calc_button = tk.Button(root, text="Calculate Age", command=calculate_age)
calc_button.pack(pady=10)

# Result label
result_label = tk.Label(root, text="")
result_label.pack()

# Run app
root.mainloop()