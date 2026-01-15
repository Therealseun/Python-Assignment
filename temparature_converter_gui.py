import tkinter as tk
from tkinter import messagebox

def console_converter():
    print("TEMPERATURE CONVERTER")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        c = float(input("Enter temperature in Celsius: "))
        f = (c * 9/5) + 32
        print("Temperature:", f, "°F")

    elif choice == "2":
        f = float(input("Enter temperature in Fahrenheit: "))
        c = (f - 32) * 5/9
        print("Temperature:", c, "°C")

    elif choice == "3":
        c = float(input("Enter temperature in Celsius: "))
        k = c + 273.15
        print("Temperature:", k, "K")

    elif choice == "4":
        k = float(input("Enter temperature in Kelvin: "))
        c = k - 273.15
        print("Temperature:", c, "°C")

    else:
        print("Invalid choice")


def gui_converter():
    def convert():
        try:
            temp = float(temp_entry.get())
            choice = option.get()

            if choice == "C to F":
                result = (temp * 9/5) + 32
                output.set(f"{result:.2f} °F")

            elif choice == "F to C":
                result = (temp - 32) * 5/9
                output.set(f"{result:.2f} °C")

            elif choice == "C to K":
                result = temp + 273.15
                output.set(f"{result:.2f} K")

            elif choice == "K to C":
                result = temp - 273.15
                output.set(f"{result:.2f} °C")

        except:
            messagebox.showerror("Error", "Enter a valid number")

    app = tk.Tk()
    app.title("Temperature Converter")
    app.geometry("300x300")

    tk.Label(app, text="Enter Temperature").pack(pady=5)
    temp_entry = tk.Entry(app)
    temp_entry.pack()

    tk.Label(app, text="Select Conversion").pack(pady=5)
    option = tk.StringVar(value="C to F")
    tk.OptionMenu(app, option, "C to F", "F to C", "C to K", "K to C").pack()

    tk.Button(app, text="Convert", command=convert).pack(pady=10)

    output = tk.StringVar()
    tk.Label(app, textvariable=output, font=("Arial", 14)).pack(pady=10)

    app.mainloop()


mode = input("Enter mode (console/gui): ").lower()

if mode == "console":
    console_converter()
elif mode == "gui":
    gui_converter()
else:
    print("Invalid mode")
