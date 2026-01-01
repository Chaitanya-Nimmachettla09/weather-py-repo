import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from CTkMessagebox import CTkMessagebox

import random

# ---------------- APP CONFIG ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- THEME COLORS ----------------
BG = "#070f1e"        # deep dark blue (background)
CARD = "#0e1a2b"      # slightly lighter blue (cards)
ACCENT = "#1f6feb"   # blue highlight (buttons, focus)
TEXT = "#e6edf3"     # main text
SUB = "#9da7b3"      # secondary text

ALLOWED_CITIES = {
    "hyderabad",
    "chennai",
    "bengaluru",
    "bangalore",
    "mumbai",
    "delhi",
    "kolkata",
    "pune"
}





# ---------------- APP ----------------
app = ctk.CTk()
app.title("Weather Dashboard")
app.geometry("1150x700")
app.configure(fg_color=BG)


# ---------------- HEADER ----------------
header = ctk.CTkFrame(app, fg_color=BG)
header.pack(fill="x", padx=30, pady=15)

ctk.CTkLabel(
    header,
    text="☁ Weather",
    font=("Segoe UI", 26, "bold")
).pack(side="left")

# -------- CITY ENTRY (CENTER) --------
search_frame = ctk.CTkFrame(header, fg_color=BG)
search_frame.pack(side="left", expand=True)

city_entry = ctk.CTkEntry(
    search_frame,
    width=300,
    height=38,
    placeholder_text="Enter city name",
    corner_radius=18
)
city_entry.pack(side="left", padx=10)

# -------- SEARCH BUTTON --------
def update_weather():
    city = city_entry.get().strip().lower()

    # Empty input
    if not city:
        return

    # City validation
    if city not in ALLOWED_CITIES:
        location_label.configure(
            text="City not supported",
            text_color="red"
        )
        temp_label.configure(text="--°C")
        condition_label.configure(text="Invalid city")
        return

    # Valid city
    location_label.configure(
        text=city.title(),
        text_color=SUB
    )

    # ---- MOCK WEATHER DATA ----
    temp = random.randint(22, 34)
    humidity = random.randint(30, 80)
    wind = random.randint(3, 15)
    pressure = random.randint(1005, 1025)

    condition = random.choice(["Sunny", "Cloudy", "Rainy", "Clear"])

    # Update main
    temp_label.configure(text=f"{temp}°C")
    condition_label.configure(text=condition)

    # Update stats cards
    humidity_label.configure(text=f"{humidity}%")
    wind_label.configure(text=f"{wind} km/h")
    pressure_label.configure(text=f"{pressure} mb")

    update_graph()
    update_forecast()


search_btn = ctk.CTkButton(
    search_frame,
    text="Search",
    width=90,
    command=update_weather
)
search_btn.pack(side="left")

city_entry.bind("<Return>", lambda e: update_weather())

# -------- LOCATION (RIGHT) --------
location_label = ctk.CTkLabel(
    header,
    text="Auto-detected location",
    text_color=SUB
)
location_label.pack(side="right")

# ---------------- MAIN WEATHER CARD ----------------
main_card = ctk.CTkFrame(app, fg_color=CARD, corner_radius=25)
main_card.pack(padx=30, pady=15, fill="x")

temp_label = ctk.CTkLabel(
    main_card,
    text="--°C",
    font=("Segoe UI", 52, "bold")
)
temp_label.pack(pady=(25, 5))

condition_label = ctk.CTkLabel(
    main_card,
    text="Enter a city",
    font=("Segoe UI", 16),
    text_color=SUB
)
condition_label.pack(pady=(0, 25))

# ---------------- STATS CARDS ----------------
# ---------------- STATS CONTAINER ----------------
stats_frame = ctk.CTkFrame(app, fg_color=BG)
stats_frame.pack(padx=30, pady=10, fill="x")

def stat_card(title, initial_text):
    card = ctk.CTkFrame(
        stats_frame,
        fg_color=CARD,
        corner_radius=20,
        width=220,
        height=130
    )
    card.pack(side="left", padx=15)
    card.pack_propagate(False)

    ctk.CTkLabel(
        card,
        text=title,
        text_color=SUB,
        font=("Segoe UI", 13)
    ).pack(pady=(20, 5))

    value_label = ctk.CTkLabel(
        card,
        text=initial_text,
        font=("Segoe UI", 22, "bold"),
        text_color=TEXT
    )
    value_label.pack()

    return value_label


humidity_label = stat_card("Humidity 💧", "--%")
wind_label = stat_card("Wind 🌬", "-- km/h")
pressure_label = stat_card("Pressure 🌡", "---- mb")



# ---------------- HOURLY GRAPH ----------------
graph_card = ctk.CTkFrame(app, fg_color=CARD, corner_radius=25)
graph_card.pack(padx=30, pady=20, fill="x")

fig, ax = plt.subplots(figsize=(8, 3))
fig.patch.set_facecolor(CARD)
ax.set_facecolor(CARD)

def update_graph():
    ax.clear()
    temps = [random.randint(20, 35) for _ in range(8)]
    ax.plot(temps, marker="o")
    ax.set_title("Hourly Temperature", color="white")
    ax.tick_params(colors="white")

canvas = FigureCanvasTkAgg(fig, master=graph_card)
canvas.get_tk_widget().pack(pady=15)
canvas.draw()


# ---------------- 7 DAY FORECAST ----------------
forecast_container = ctk.CTkFrame(
    app,
    fg_color=CARD,
    corner_radius=25,
    height=190
)
forecast_container.pack(
    padx=30,
    pady=(10, 30),
    fill="x"
)
forecast_container.pack_propagate(False)

forecast_frame = ctk.CTkFrame(
    forecast_container,
    fg_color=CARD
)
forecast_frame.pack(expand=True)

forecast_cards = []

def update_forecast():
    for card in forecast_cards:
        card.destroy()
    forecast_cards.clear()

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    symbols = ["☀", "☁", "☁", "☁", "☁", "☂", "☂"]


    for i, day in enumerate(days):
        card = ctk.CTkFrame(
            forecast_frame,
            fg_color=BG,
            corner_radius=18,
            width=120,
            height=140
        )
        card.pack(side="left", padx=10)
        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=day,
            font=("Segoe UI", 14, "bold"),
            text_color=TEXT
        ).pack(pady=(12, 4))

        ctk.CTkLabel(
    card,
    text=symbols[i],
    font=("Segoe UI", 28),
    text_color=TEXT
).pack(pady=4)


        ctk.CTkLabel(
            card,
            text=f"{random.randint(24, 35)}° / {random.randint(15, 23)}°",
            font=("Segoe UI", 13),
            text_color=SUB
        ).pack(pady=6)

        forecast_cards.append(card)

update_graph()
update_forecast()
app.mainloop()


