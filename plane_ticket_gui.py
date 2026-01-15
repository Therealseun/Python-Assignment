import random
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import messagebox

flight_times = {
    "lagos": 60,
    "abuja": 50,
    "port harcourt": 70,
    "enugu": 65,
    "benin": 55,
    "uyo": 75
}

base_prices = {
    "lagos": 50000,
    "abuja": 45000,
    "port harcourt": 60000,
    "enugu": 55000,
    "benin": 48000,
    "uyo": 65000
}

weather_list = ["Sunny", "Rainy", "Stormy", "Windy", "Foggy"]

def issue_ticket():
    try:
        name = name_entry.get()
        age = int(age_entry.get())
        destination = destination_entry.get().lower()
        date_input = date_entry.get()
        time_input = time_entry.get()
        travel_class = class_var.get()
        pet = pet_var.get()

        if destination not in flight_times:
            messagebox.showerror("Error", "Destination not available")
            return

        flight_date = datetime.strptime(date_input, "%Y-%m-%d")
        if flight_date.day == 13:
            messagebox.showerror("Error", "No flights on the 13th")
            return

        weather = random.choice(weather_list)
        delay = random.randint(20, 120) if weather in ["Stormy", "Foggy"] else 0

        class_fee = {"First":150000, "Business":80000, "Economy":0}[travel_class]
        pet_fee = 30000 if pet == "Yes" else 0

        price = base_prices[destination] + class_fee + pet_fee

        departure_time = datetime.strptime(time_input, "%H:%M")
        departure = datetime.combine(flight_date.date(), departure_time.time()) + timedelta(minutes=delay)
        arrival = departure + timedelta(minutes=flight_times[destination])

        ticket = f"""
PLANE TICKET

Name: {name}
Age: {age}
Destination: {destination.title()}
Class: {travel_class}
Pet: {pet}
Price: ₦{price}

Weather: {weather}
Delay: {delay} minutes

Departure: {departure.strftime('%Y-%m-%d %H:%M')}
Arrival: {arrival.strftime('%Y-%m-%d %H:%M')}
"""

        messagebox.showinfo("Ticket Issued", ticket)

    except:
        messagebox.showerror("Error", "Invalid input")

app = tk.Tk()
app.title("Nigerian Plane Ticket Issuer")
app.geometry("400x500")

tk.Label(app, text="Passenger Name").pack()
name_entry = tk.Entry(app)
name_entry.pack()

tk.Label(app, text="Age").pack()
age_entry = tk.Entry(app)
age_entry.pack()

tk.Label(app, text="Destination").pack()
destination_entry = tk.Entry(app)
destination_entry.pack()

tk.Label(app, text="Flight Date (YYYY-MM-DD)").pack()
date_entry = tk.Entry(app)
date_entry.pack()

tk.Label(app, text="Departure Time (HH:MM)").pack()
time_entry = tk.Entry(app)
time_entry.pack()

tk.Label(app, text="Class").pack()
class_var = tk.StringVar(value="Economy")
tk.OptionMenu(app, class_var, "First", "Business", "Economy").pack()

tk.Label(app, text="Traveling with Pet?").pack()
pet_var = tk.StringVar(value="No")
tk.OptionMenu(app, pet_var, "Yes", "No").pack()

tk.Button(app, text="Issue Ticket", command=issue_ticket).pack(pady=20)

app.mainloop()
