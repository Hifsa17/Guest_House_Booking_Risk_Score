
import random
import pandas as pd

random.seed(42)

# Booking categories
room_types = ["Single", "Double", "Family"]
channels = ["Website", "Phone", "Booking.com"]
seasons = ["Peak", "Normal", "Off season"]

bookings = []

# Generate 2000 bookings
for i in range(1, 2001):

    room = random.choice(room_types)

    if room == "Single":
        guests = 1
    elif room == "Double":
        guests = 2
    else:
        guests = random.randint(3, 5)

    nights = random.randint(1, 7)
    lead_time = random.randint(0, 60)
    deposit = random.choice(["Yes", "No"])
    channel = random.choice(channels)
    season = random.choice(seasons)
    previous_stays = random.randint(0, 5)

    # Calculate booking risk
    risk = 0.05

    if lead_time > 30:
        risk += 0.15
    if deposit == "No":
        risk += 0.20
    if previous_stays == 0:
        risk += 0.10
    if channel == "Phone":
        risk += 0.05
    if season == "Off season":
        risk += 0.05

    risk = min(risk, 0.80)

    status = 1 if random.random() < risk else 0

    booking = {
        "Booking ID": i,
        "Guests": guests,
        "Nights": nights,
        "Room type": room,
        "Lead time": lead_time,
        "Deposit paid": deposit,
        "Channel": channel,
        "Season": season,
        "Previous stays": previous_stays,
        "No-show or late cancellation": status
    }

    bookings.append(booking)

# Create DataFrame
df = pd.DataFrame(bookings)

# Save CSV file
df.to_csv("guest_house_bookings.csv", index=False)

print("Dataset generated successfully!")
print("Total bookings:", len(df))
print(df["No-show or late cancellation"].value_counts())
