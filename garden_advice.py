# Garden Advice App
# This app gives gardening tips based on the month and season.

# TODO: Replace hardcoded values with constants or a dictionary/list for months and seasons.
month = "October"
season = "Spring"

# TODO: Turn this block of code into a function called get_seasonal_advice()
if season == "Spring":
    print("Spring is a great time to plant seeds and prepare your soil.")
elif season == "Summer":
    print("Water your plants early in the morning to avoid evaporation.")
elif season == "Autumn":
    print("Time to harvest and clear away dead plants.")
elif season == "Winter":
    print("Protect your plants from frost and reduce watering.")
else:
    print("Please enter a valid season.")

# TODO: Turn this block of code into a function called get_monthly_tip()
if month == "October":
    print("October tip: Start planting summer vegetables like tomatoes.")
elif month == "January":
    print("January tip: Prune fruit trees while they are dormant.")
else:
    print("No specific tip available for this month yet.")

# TODO: Add comments/docstrings throughout this file explaining what each part does.

# TODO: Add a function called display_welcome_message() that prints a
# friendly welcome message when the app starts, instead of having no greeting at all.

print("Thank you for using the Garden Advice App!")
