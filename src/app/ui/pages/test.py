import customtkinter as ctk

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Responsive Grid Example")
app.geometry("900x560")
app.minsize(650, 400)

# The app has one flexible column and one flexible main row.
app.grid_columnconfigure(0, weight=1)
app.grid_rowconfigure(1, weight=1)

# -------------------------
# Header
# -------------------------

header = ctk.CTkFrame(app)
header.grid(
    row=0,
    column=0,
    sticky="ew",
    padx=16,
    pady=(16, 8)
)

# Header column 0 expands; column 1 stays near its natural size.
header.grid_columnconfigure(0, weight=1)

ctk.CTkLabel(
    header,
    text="My Dashboard",
    font=ctk.CTkFont(size=22, weight="bold")
).grid(row=0, column=0, sticky="w", padx=12, pady=12)

ctk.CTkButton(
    header,
    text="Settings",
    width=100
).grid(row=0, column=1, padx=12, pady=12)

# -------------------------
# Main body
# -------------------------

body = ctk.CTkFrame(app)
body.grid(
    row=1,
    column=0,
    sticky="nsew",
    padx=16,
    pady=(8, 16)
)

# Sidebar stays fixed-ish; content receives remaining width.
body.grid_columnconfigure(0, weight=0, minsize=180)
body.grid_columnconfigure(1, weight=1)
body.grid_rowconfigure(0, weight=1)

# -------------------------
# Sidebar
# -------------------------

sidebar = ctk.CTkFrame(body)
sidebar.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=0)

ctk.CTkLabel(
    sidebar,
    text="Navigation",
    font=ctk.CTkFont(weight="bold")
).pack(padx=16, pady=(20, 12), anchor="w")

ctk.CTkButton(sidebar, text="Overview").pack(
    padx=16, pady=6, fill="x"
)

ctk.CTkButton(sidebar, text="Transactions").pack(
    padx=16, pady=6, fill="x"
)

ctk.CTkButton(sidebar, text="Reports").pack(
    padx=16, pady=6, fill="x"
)

# -------------------------
# Content area
# -------------------------

content = ctk.CTkFrame(body)
content.grid(row=0, column=1, sticky="nsew", padx=(8, 0), pady=0)

content.grid_columnconfigure(0, weight=1)
content.grid_rowconfigure(1, weight=1)

ctk.CTkLabel(
    content,
    text="Overview",
    font=ctk.CTkFont(size=20, weight="bold")
).grid(row=0, column=0, sticky="w", padx=16, pady=16)

# -------------------------
# Responsive cards
# -------------------------

cards = ctk.CTkFrame(content)
cards.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 16))

# Both columns and rows expand equally.
cards.grid_columnconfigure(0, weight=1, uniform="card_columns")
cards.grid_columnconfigure(1, weight=1, uniform="card_columns")
cards.grid_rowconfigure(0, weight=1, uniform="card_rows")
cards.grid_rowconfigure(1, weight=1, uniform="card_rows")

card_data = [
    ("Income", "£2,400"),
    ("Expenses", "£1,650"),
    ("Savings", "£750"),
    ("Balance", "£4,200"),
]

for index, (title, value) in enumerate(card_data):
    row = index // 2
    column = index % 2

    card = ctk.CTkFrame(cards)
    card.grid(
        row=row,
        column=column,
        sticky="nsew",
        padx=8,
        pady=8
    )

    ctk.CTkLabel(
        card,
        text=title,
        font=ctk.CTkFont(size=14)
    ).pack(padx=16, pady=(24, 4))

    ctk.CTkLabel(
        card,
        text=value,
        font=ctk.CTkFont(size=24, weight="bold")
    ).pack(padx=16, pady=(4, 24))

app.mainloop()