import os
import tkinter as tk
from tkinter import ttk, messagebox
from dotenv import load_dotenv
import requests

load_dotenv()
API_KEY = os.getenv("API_KEY")

def get_rates():
    """Fetch latest rates from CurrencyFreaks API"""
    url = f"https://api.currencyfreaks.com/v2.0/rates/latest?apikey={API_KEY}"
    response = requests.get(url).json()
    return response.get("rates", {})

def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_currency = from_currency_var.get()
        to_currency = to_currency_var.get()

        rates = get_rates()
        if not rates:
            messagebox.showerror("Error", "Failed to fetch rates. Check API key.")
            return

        if from_currency not in rates or to_currency not in rates:
            messagebox.showerror("Error", "Unsupported currency code.")
            return

        # Convert: amount → USD → target currency
        amount_in_usd = amount / float(rates[from_currency])
        converted = amount_in_usd * float(rates[to_currency])

        result_label.config(
            text=f"{amount:.2f} {from_currency} = {converted:.2f} {to_currency}"
        )
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# ---------------- UI ----------------
root = tk.Tk()
root.title("Currency Converter")
root.geometry("400x250")
root.resizable(False, False)

# Fetch rates once for dropdown options
all_rates = get_rates()
currencies = sorted(all_rates.keys()) if all_rates else ["USD", "EUR", "INR", "NGN"]

# Amount input
tk.Label(root, text="Amount:").pack(pady=5)
amount_entry = tk.Entry(root, width=20)
amount_entry.pack()
amount_entry.insert(0, "100")  # default amount

# From currency
tk.Label(root, text="From Currency:").pack(pady=5)
from_currency_var = tk.StringVar(value="USD")  # default USD
from_currency_dropdown = ttk.Combobox(root, textvariable=from_currency_var, values=currencies, state="readonly")
from_currency_dropdown.pack()

# To currency
tk.Label(root, text="To Currency:").pack(pady=5)
to_currency_var = tk.StringVar(value="NGN")  # default NGN
to_currency_dropdown = ttk.Combobox(root, textvariable=to_currency_var, values=currencies, state="readonly")
to_currency_dropdown.pack()

# Convert button
convert_button = tk.Button(root, text="Convert", command=convert_currency, bg="green", fg="white")
convert_button.pack(pady=10)

# Result
result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

root.mainloop()
