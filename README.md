# 🧾 Stationary Shop Billing System

A console-based **Stationary Shop Billing System** built with Python. This CLI application simulates a real-world point-of-sale (POS) experience — customers can browse items, add them to a cart, remove items, choose a payment method, and receive a fully formatted digital bill.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 📌 Table of Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [Demo Preview](#-demo-preview)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [How It Works](#-how-it-works)
- [Sample Bill Output](#-sample-bill-output)
- [Future Improvements](#-future-improvements)
- [Author](#-author)
- [License](#-license)

---

## 📖 About the Project

This project is a **command-line billing application** for a stationary shop, developed to practice and demonstrate core Python programming concepts such as dictionaries, loops, conditionals, string formatting, and input validation. It replicates a real shop checkout flow — from browsing the item catalog to generating a final itemized receipt.

---

## ✨ Features

- 🛍️ **50+ Stationary Items** across categories (notebooks, pens, art supplies, office essentials, bags, and more)
- 🛒 **Add to Cart** with quantity selection and input validation
- ❌ **Remove Items** from the cart before checkout
- 💰 **Automatic 10% Discount** applied on the total bill
- 💵 **Cash Payment** support with real-time change calculation
- 💳 **Online Payment** support via account transfer simulation
- 🧾 **Auto-Generated Bill** with customer details, date, time, itemized list, and totals
- ✅ **Input Validation** to prevent invalid entries (non-numeric input, invalid quantities, out-of-range choices)
- ⏳ **Loading Animation** for a polished startup experience

---

## 🎬 Demo Preview

```
Loading...
--      --      --      --      --      --      --
Welcome To Our Stationary Shop

Enter your name: John Doe
Enter your phone number: 9876543210
Enter your address: 123 Main Street

===== AVAILABLE ITEMS =====
1. Notebook                  = 120 Rs
2. Spiral Notebook            = 180 Rs
3. Textbook                   = 500 Rs
...
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3** | Core programming language |
| `time` module | Loading animation & delays |
| `datetime` module | Bill date & time generation |

No external dependencies required — runs with a standard Python installation.

---

## 📂 Project Structure

```
stationary-shop-billing-system/
│
├── stationary_billing.py   # Main application script
└── README.md                # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have **Python 3.x** installed on your system. Check with:

```bash
python --version
```

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/stationary-shop-billing-system.git
   cd stationary-shop-billing-system
   ```

2. **Run the application**

   ```bash
   python stationary_billing.py
   ```

That's it — no additional packages or setup required!

---

## ⚙️ How It Works

1. **Welcome Screen** – A short loading animation greets the customer.
2. **Customer Details** – Collects name, phone number, and address.
3. **Browse Catalog** – Displays all available stationary items with prices.
4. **Add to Cart** – Customer selects item numbers and quantities in a loop until they enter `0`.
5. **Edit Cart** – Optionally review and remove items before checkout.
6. **Apply Discount** – A flat 10% discount is automatically applied to the total.
7. **Choose Payment** – Pay via `cash` (with change calculation) or `online` (account transfer simulation).
8. **Generate Bill** – A neatly formatted receipt is printed with all order details.

---

## 🧾 Sample Bill Output

```
=======================================================
        🧾 STATIONARY SHOP BILL 🧾
=======================================================
Date          : 01-08-2026
Time          : 10:45:AM
-------------------------------------------------------
Customer Name : John Doe
Phone Number  : 9876543210
Address       : 123 Main Street
-------------------------------------------------------
Item                       Qty   Price     Total
-------------------------------------------------------
Notebook                     2     120       240
Ball Pen                     3      40       120
-------------------------------------------------------
Total Amount                  : 360 Rs
Discount (10%)                 : 36 Rs
Final Payable                  : 324 Rs
Total Items                    : 5
=======================================================
🙏 Thank you for shopping with us 🙏
```

---

## 🔮 Future Improvements

- [ ] Save bills to a `.txt` or `.pdf` file
- [ ] Add a search/filter feature for items
- [ ] Store transaction history in a database (SQLite)
- [ ] Build a GUI version using Tkinter or a web version using Flask
- [ ] Add support for multiple discount tiers / coupon codes
- [ ] Email the bill to the customer automatically

---

## 👤 Author

**M. Ahsan Idrees**

- 🐙 GitHub: [@your-username](https://github.com/ahsanidreesnns8)
- 💼 LinkedIn: [Your Name](www.linkedin.com/in/m-ahsan-idrees-664126329)
- 📧 Email: ahsanidreesnns8@gmail.com

If you found this project helpful, consider giving it a ⭐ on GitHub!

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute it for learning or personal projects.

```
MIT License

Copyright (c) 2026 Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software.
```

---

<p align="center">Made with ❤️ and Python</p>
