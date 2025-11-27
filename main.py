import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import os
from datetime import datetime

# Set appearance mode and theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BILLS_DIR = "bills"


class RetailBillingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Retail Billing System")
        self.root.geometry("950x600")

        # ---------- VARIABLES ----------
        self.cust_name = ctk.StringVar()
        self.cust_phone = ctk.StringVar()
        self.bill_no = ctk.StringVar()
        self.bill_no.set(str(random.randint(1000, 9999)))

        # Item quantities (start at 0)
        self.qty_rice = ctk.IntVar(value=0)
        self.qty_oil = ctk.IntVar(value=0)
        self.qty_coke = ctk.IntVar(value=0)

        # Totals
        self.med_total = ctk.DoubleVar(value=0.0)
        self.groc_total = ctk.DoubleVar(value=0.0)
        self.drink_total = ctk.DoubleVar(value=0.0)

        # Tax breakdown
        self.tax_med = ctk.DoubleVar(value=0.0)
        self.tax_groc = ctk.DoubleVar(value=0.0)
        self.tax_drinks = ctk.DoubleVar(value=0.0)

        # Base total (before discount) & net total (after discount)
        self.base_total = ctk.DoubleVar(value=0.0)
        self.net_total = ctk.DoubleVar(value=0.0)

        # Discount & payment mode
        self.discount_percent = ctk.DoubleVar(value=0.0)
        self.payment_mode = ctk.StringVar(value="Cash")

        # ---------- GUI LAYOUT ----------
        self.build_customer_frame()
        self.build_items_frame()
        self.build_bill_area()
        self.build_buttons_and_totals_frame()

        self.welcome_bill()

    # ---------- UI FRAMES ----------

    def build_customer_frame(self):
        frame = ctk.CTkFrame(self.root, width=500, height=100)
        frame.place(x=10, y=10)

        ctk.CTkLabel(frame, text="Name").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        ctk.CTkEntry(frame, textvariable=self.cust_name, width=150).grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(frame, text="Phone").grid(row=0, column=2, sticky="w", padx=5, pady=5)
        ctk.CTkEntry(frame, textvariable=self.cust_phone, width=120).grid(row=0, column=3, padx=5, pady=5)

        ctk.CTkLabel(frame, text="Bill No").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        ctk.CTkEntry(frame, textvariable=self.bill_no, width=100, state="disabled").grid(row=1, column=1, padx=5, pady=5)

    def build_items_frame(self):
        frame = ctk.CTkFrame(self.root, width=500, height=200)
        frame.place(x=10, y=120)

        # Grocery
        ctk.CTkLabel(frame, text="Rice (₹60/kg)").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        ctk.CTkEntry(frame, textvariable=self.qty_rice, width=100).grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(frame, text="Oil (₹150/L)").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        ctk.CTkEntry(frame, textvariable=self.qty_oil, width=100).grid(row=1, column=1, padx=5, pady=5)

        # Cold Drink
        ctk.CTkLabel(frame, text="Coke (₹40)").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        ctk.CTkEntry(frame, textvariable=self.qty_coke, width=100).grid(row=2, column=1, padx=5, pady=5)

    def build_bill_area(self):
        frame = ctk.CTkFrame(self.root, width=410, height=550)
        frame.place(x=520, y=10)

        self.txt_bill = tk.Text(frame, font=("Courier New", 10))
        self.txt_bill.pack(fill="both", expand=True)

    def build_buttons_and_totals_frame(self):
        frame = ctk.CTkFrame(self.root, width=500, height=230)
        frame.place(x=10, y=330)

        # Buttons
        ctk.CTkButton(frame, text="Calculate Total", width=120,
                      command=self.calculate_totals).grid(row=0, column=0, padx=5, pady=5)

        ctk.CTkButton(frame, text="Generate Bill", width=120,
                      command=self.generate_bill).grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkButton(frame, text="Save Bill", width=120,
                      command=self.save_bill).grid(row=0, column=2, padx=5, pady=5)

        ctk.CTkButton(frame, text="Search Bill", width=120,
                      command=self.search_bill).grid(row=1, column=0, padx=5, pady=5)

        ctk.CTkButton(frame, text="Clear", width=120,
                      command=self.clear_data).grid(row=1, column=1, padx=5, pady=5)

        ctk.CTkButton(frame, text="Daily Summary", width=120,
                      command=self.daily_summary).grid(row=1, column=2, padx=5, pady=5)

        # Totals & tax panel
        totals_frame = ctk.CTkFrame(frame)
        totals_frame.grid(row=2, column=0, columnspan=3, pady=5, sticky="we")

        ctk.CTkLabel(totals_frame, text="Grocery Total:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(totals_frame, textvariable=self.groc_total).grid(row=0, column=1, sticky="e", padx=5, pady=2)

        ctk.CTkLabel(totals_frame, text="Drinks Total:").grid(row=1, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(totals_frame, textvariable=self.drink_total).grid(row=1, column=1, sticky="e", padx=5, pady=2)

        ctk.CTkLabel(totals_frame, text="Tax Groc (5%):").grid(row=2, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(totals_frame, textvariable=self.tax_groc).grid(row=2, column=1, sticky="e", padx=5, pady=2)

        ctk.CTkLabel(totals_frame, text="Tax Drinks (10%):").grid(row=3, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(totals_frame, textvariable=self.tax_drinks).grid(row=3, column=1, sticky="e", padx=5, pady=2)

        ctk.CTkLabel(totals_frame, text="Base Total:").grid(row=4, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(totals_frame, textvariable=self.base_total).grid(row=4, column=1, sticky="e", padx=5, pady=2)

        ctk.CTkLabel(totals_frame, text="Discount (%):").grid(row=5, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkEntry(totals_frame, textvariable=self.discount_percent, width=80).grid(row=5, column=1, sticky="e", padx=5, pady=2)

        ctk.CTkLabel(totals_frame, text="Net Payable:").grid(row=6, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(totals_frame, textvariable=self.net_total).grid(row=6, column=1, sticky="e", padx=5, pady=2)

        # Payment mode
        options_frame = ctk.CTkFrame(frame)
        options_frame.grid(row=3, column=0, columnspan=3, pady=5, sticky="we")

        ctk.CTkLabel(options_frame, text="Payment Mode:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        modes = ["Cash", "UPI", "Card", "Other"]
        ctk.CTkOptionMenu(options_frame, variable=self.payment_mode, values=modes).grid(row=0, column=1, sticky="w", padx=5, pady=5)

    # ---------- LOGIC ----------

    def calculate_totals(self):
        try:
            q_rice = self.qty_rice.get()
            q_oil = self.qty_oil.get()
            q_coke = self.qty_coke.get()

            if q_rice < 0 or q_oil < 0 or q_coke < 0:
                raise ValueError("Quantities cannot be negative")

            # Prices
            price_rice = 60
            price_oil = 150
            price_coke = 40

            # Subtotals
            grocery_total = (q_rice * price_rice) + (q_oil * price_oil)
            drinks_total = q_coke * price_coke
            medical_total = 0  # no medical items yet

            self.groc_total.set(grocery_total)
            self.drink_total.set(drinks_total)
            self.med_total.set(medical_total)

            # Taxes
            tax_med = medical_total * 0.05
            tax_groc = grocery_total * 0.05
            tax_drinks = drinks_total * 0.10

            self.tax_med.set(tax_med)
            self.tax_groc.set(tax_groc)
            self.tax_drinks.set(tax_drinks)

            # Base total (before discount)
            base_total = medical_total + grocery_total + drinks_total + tax_med + tax_groc + tax_drinks
            self.base_total.set(base_total)

            # Discount
            discount = self.discount_percent.get()
            if discount < 0 or discount > 100:
                raise ValueError("Discount must be between 0 and 100")

            discount_amount = base_total * (discount / 100.0)
            net_total = base_total - discount_amount
            self.net_total.set(net_total)

            messagebox.showinfo("Total", f"Net Payable: ₹{net_total:.2f}")
        except Exception as e:
            messagebox.showerror("Error", f"Calculation error: {e}")

    def welcome_bill(self):
        self.txt_bill.delete("1.0", tk.END)
        self.txt_bill.insert(tk.END, "        SMART RETAIL STORE\n")
        self.txt_bill.insert(tk.END, "           Billing System\n")
        self.txt_bill.insert(tk.END, "-" * 40 + "\n")

    def generate_bill(self):
        if not self.cust_name.get().strip():
            messagebox.showerror("Error", "Customer name is required")
            return

        # Recalculate to ensure values are updated
        self.calculate_totals()

        self.txt_bill.delete("1.0", tk.END)
        self.txt_bill.insert(tk.END, "        SMART RETAIL STORE\n")
        self.txt_bill.insert(tk.END, f"Bill No: {self.bill_no.get()}\n")
        self.txt_bill.insert(
            tk.END,
            f"Date  : {datetime.now().strftime('%d-%m-%Y %H:%M')}\n"
        )
        self.txt_bill.insert(
            tk.END,
            f"Cust  : {self.cust_name.get()}  Ph: {self.cust_phone.get()}\n"
        )
        self.txt_bill.insert(
            tk.END,
            f"Pay   : {self.payment_mode.get()}\n"
        )
        self.txt_bill.insert(tk.END, "-" * 40 + "\n")
        self.txt_bill.insert(tk.END, f"{'Item':12}{'Qty':>5}{'Price':>8}{'Total':>10}\n")
        self.txt_bill.insert(tk.END, "-" * 40 + "\n")

        def add_item(name, qty, price):
            if qty > 0:
                total = qty * price
                line = f"{name:12}{qty:>5}{price:>8}{total:>10}\n"
                self.txt_bill.insert(tk.END, line)

        q_rice = self.qty_rice.get()
        q_oil = self.qty_oil.get()
        q_coke = self.qty_coke.get()

        add_item("Rice", q_rice, 60)
        add_item("Oil", q_oil, 150)
        add_item("Coke", q_coke, 40)

        self.txt_bill.insert(tk.END, "-" * 40 + "\n")
        self.txt_bill.insert(
            tk.END, f"Grocery Total : ₹{self.groc_total.get():.2f}\n"
        )
        self.txt_bill.insert(
            tk.END, f"Drinks Total  : ₹{self.drink_total.get():.2f}\n"
        )
        self.txt_bill.insert(
            tk.END, f"Tax Groc (5%) : ₹{self.tax_groc.get():.2f}\n"
        )
        self.txt_bill.insert(
            tk.END, f"Tax Drinks(10%): ₹{self.tax_drinks.get():.2f}\n"
        )
        self.txt_bill.insert(
            tk.END, f"Base Total    : ₹{self.base_total.get():.2f}\n"
        )
        self.txt_bill.insert(
            tk.END, f"Discount (%)  : {self.discount_percent.get():.2f}%\n"
        )
        self.txt_bill.insert(
            tk.END, f"Net Payable   : ₹{self.net_total.get():.2f}\n"
        )
        self.txt_bill.insert(tk.END, "-" * 40 + "\n")

    def save_bill(self):
        bill_text = self.txt_bill.get("1.0", tk.END).strip()
        if not bill_text:
            messagebox.showerror("Error", "No bill to save")
            return

        today_key = datetime.now().strftime("%Y%m%d")
        filename = os.path.join(BILLS_DIR, f"{today_key}_{self.bill_no.get()}.txt")
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(bill_text)
            messagebox.showinfo("Saved", f"Bill saved as {os.path.basename(filename)}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save bill: {e}")

    def search_bill(self):
        try:
            bno = simpledialog.askstring("Search Bill", "Enter Bill Number")
            if not bno:
                return

            target_file = None
            # Look for file with pattern *_billno.txt or billno.txt (old style)
            for fname in os.listdir(BILLS_DIR):
                if fname.endswith(f"_{bno}.txt") or fname == f"{bno}.txt":
                    target_file = os.path.join(BILLS_DIR, fname)
                    break

            if not target_file or not os.path.exists(target_file):
                messagebox.showerror("Not Found", "Bill not found")
                return

            with open(target_file, "r", encoding="utf-8") as f:
                data = f.read()

            self.txt_bill.delete("1.0", tk.END)
            self.txt_bill.insert(tk.END, data)
        except Exception as e:
            messagebox.showerror("Error", f"Search error: {e}")

    def clear_data(self):
        self.cust_name.set("")
        self.cust_phone.set("")
        self.bill_no.set(str(random.randint(1000, 9999)))

        self.qty_rice.set(0)
        self.qty_oil.set(0)
        self.qty_coke.set(0)

        self.med_total.set(0.0)
        self.groc_total.set(0.0)
        self.drink_total.set(0.0)

        self.tax_med.set(0.0)
        self.tax_groc.set(0.0)
        self.tax_drinks.set(0.0)

        self.base_total.set(0.0)
        self.net_total.set(0.0)

        self.discount_percent.set(0.0)
        self.payment_mode.set("Cash")

        self.welcome_bill()

    def daily_summary(self):
        try:
            if not os.path.exists(BILLS_DIR):
                messagebox.showinfo("Daily Summary", "No bills directory found.")
                return

            # Ask for date key
            date_key = simpledialog.askstring(
                "Daily Summary",
                "Enter date (YYYYMMDD) or leave blank for today:",
            )
            if not date_key:
                date_key = datetime.now().strftime("%Y%m%d")

            total_bills = 0
            total_revenue = 0.0

            for fname in os.listdir(BILLS_DIR):
                if not fname.endswith(".txt"):
                    continue
                if not fname.startswith(date_key):
                    continue  # only that day's bills

                path = os.path.join(BILLS_DIR, fname)
                with open(path, "r", encoding="utf-8") as f:
                    lines = f.readlines()
                    for line in lines:
                        if "Net Payable" in line:
                            part = line.split(":")[-1].strip().replace("₹", "").strip()
                            try:
                                total_revenue += float(part)
                            except ValueError:
                                pass
                            break
                total_bills += 1

            msg = (
                f"Date: {date_key}\n"
                f"Total Bills: {total_bills}\n"
                f"Total Revenue (Net): ₹{total_revenue:.2f}"
            )
            messagebox.showinfo("Daily Summary", msg)
        except Exception as e:
            messagebox.showerror("Error", f"Summary error: {e}")


if __name__ == "__main__":
    if not os.path.exists(BILLS_DIR):
        os.makedirs(BILLS_DIR)

    root = ctk.CTk()
    app = RetailBillingApp(root)
    root.mainloop()
