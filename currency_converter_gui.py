import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        naira = float(naira_entry.get())

        rate_usd = float(usd_entry.get())
        rate_eur = float(eur_entry.get())
        rate_gbp = float(gbp_entry.get())
        rate_ghs = float(ghs_entry.get())
        rate_cad = float(cad_entry.get())

        usd = naira / rate_usd
        eur = naira / rate_eur
        gbp = naira / rate_gbp
        ghs = naira / rate_ghs
        cad = naira / rate_cad

        result = (
            f"{naira} Naira = ${usd:.2f} USD\n"
            f"{naira} Naira = €{eur:.2f} EUR\n"
            f"{naira} Naira = £{gbp:.2f} GBP\n"
            f"{naira} Naira = {ghs:.2f} GHS\n"
            f"{naira} Naira = ${cad:.2f} CAD"
        )

        messagebox.showinfo("Conversion Result", result)

    except:
        messagebox.showerror("Error", "Please enter valid numbers")

app = tk.Tk()
app.title("Naira Currency Converter")
app.geometry("400x500")

tk.Label(app, text="Amount in Naira (₦)").pack()
naira_entry = tk.Entry(app)
naira_entry.pack()

tk.Label(app, text="₦ per 1 USD").pack()
usd_entry = tk.Entry(app)
usd_entry.pack()

tk.Label(app, text="₦ per 1 EUR").pack()
eur_entry = tk.Entry(app)
eur_entry.pack()

tk.Label(app, text="₦ per 1 GBP").pack()
gbp_entry = tk.Entry(app)
gbp_entry.pack()

tk.Label(app, text="₦ per 1 GHS").pack()
ghs_entry = tk.Entry(app)
ghs_entry.pack()

tk.Label(app, text="₦ per 1 CAD").pack()
cad_entry = tk.Entry(app)
cad_entry.pack()

tk.Button(app, text="Convert", command=convert).pack(pady=20)

app.mainloop()
