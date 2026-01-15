import math
import tkinter as tk
from tkinter import messagebox

def console_calculator():
    print("SIMPLE CALCULATOR")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square")
    print("6. Square Root")
    print("7. Modulo")

    choice = input("Choose an operation (1-7): ")

    if choice in ["1", "2", "3", "4", "7"]:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            result = a + b
        elif choice == "2":
            result = a - b
        elif choice == "3":
            result = a * b
        elif choice == "4":
            if b == 0:
                print("Cannot divide by zero")
                return
            result = a / b
        elif choice == "7":
            result = a % b

    elif choice == "5":
        a = float(input("Enter number: "))
        result = a * a

    elif choice == "6":
        a = float(input("Enter number: "))
        if a < 0:
            print("Cannot square root negative number")
            return
        result = math.sqrt(a)

    else:
        print("Invalid choice")
        return

    print("Result:", result)


def gui_calculator():
    def press(value):
        entry.insert(tk.END, value)

    def clear():
        entry.delete(0, tk.END)

    def square():
        try:
            x = float(entry.get())
            entry.delete(0, tk.END)
            entry.insert(0, x * x)
        except:
            messagebox.showerror("Error", "Invalid input")

    def sqrt():
        try:
            x = float(entry.get())
            if x < 0:
                messagebox.showerror("Error", "Cannot square root negative number")
                return
            entry.delete(0, tk.END)
            entry.insert(0, math.sqrt(x))
        except:
            messagebox.showerror("Error", "Invalid input")

    def calculate():
        try:
            result = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(0, result)
        except:
            messagebox.showerror("Error", "Invalid expression")

    app = tk.Tk()
    app.title("Calculator")
    app.geometry("320x480")

    entry = tk.Entry(app, font=("Arial", 18), justify="right")
    entry.pack(fill="x", padx=10, pady=10)

    frame = tk.Frame(app)
    frame.pack()

    buttons = [
        "7","8","9","/",
        "4","5","6","*",
        "1","2","3","-",
        "0",".","%","+"
    ]

    row = 0
    col = 0

    for btn in buttons:
        tk.Button(
            frame,
            text=btn,
            width=5,
            height=2,
            command=lambda b=btn: press(b)
        ).grid(row=row, column=col)

        col += 1
        if col == 4:
            col = 0
            row += 1

    tk.Button(app, text="x²", width=10, height=2, command=square).pack(pady=5)
    tk.Button(app, text="√x", width=10, height=2, command=sqrt).pack(pady=5)
    tk.Button(app, text="=", width=10, height=2, command=calculate).pack(pady=5)
    tk.Button(app, text="Clear", width=10, height=2, command=clear).pack(pady=5)

    app.mainloop()


mode = input("Enter mode (console/gui): ").lower()

if mode == "console":
    console_calculator()
elif mode == "gui":
    gui_calculator()
else:
    print("Invalid mode")
