import tkinter as tk
from tkinter import messagebox
def calculate_denominations():
    try:
        amount =int(entry_amount.get())
        if amount < 0:
            messagebox. showerror("Error", "Please enter a validpositive amount")
            return
        notes_2000 = amount // 2000
        amount %= 2000
        notes_500 = amount // 500
        amount %= 500
        notes_100 = amount // 100
        notes_100 = amount // 100
        label_2000.config(text=f"₹2000 Notes: {notes_2000}")
        label_500.config(text=f"₹500 Notes: {notes_500}")
        label_100.config(text=f"₹100 Notes: {notes_100}")
    except ValueError:
        messagebox. showerror("Error", "Please enter a valid number")
root = tk. Tk()
root.title("Denomination Calculator")
root.geometry("350x300")
root.resizable(False, False)
heading = tk. Label(root, text="Denomination Calculator", font=("Arial", 16, "bold"))
heading.pack(pady=10)
frame = tk. Frame(root)
frame.pack(pady=10)
label_amount = tk.Label(frame, text="Enter Amount ₹:")
label_amount.grid(row=0, column=0, padx=5)
entry_amount = tk. Entry(frame)
entry_amount.grid(row=0, column=1)
btn_calculate = tk. Button(root, text="Calculate",
command=calculate_denominations)
btn_calculate.pack(pady=10)
label_2000 = tk. Label(root, text="₹2000 Notes: 0", font=("Arial", 12))
label_2000.pack(pady=5)
label_500 = tk.Label(root, text="₹500 Notes: 0", font=("Arial", 12))
label_500.pack(pady=5)
label_100 = tk.Label(root, text="₹100 Notes: 0", font=("Arial", 12))
label_100.pack(pady=5)
root.mainloop()