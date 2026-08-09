"""
Garden Advice App
This app gives gardening tips based on the month and season.
"""

month = "October"
season = "Spring"


def display_welcome_message():
    """Print a friendly welcome message when the app starts."""
    print("Welcome to the Garden Advice App! Let's find some tips for your garden.")


def get_seasonal_advice(season):
    """Return a gardening tip based on the given season."""
    if season == "Spring":
        return "Spring is a great time to plant seeds and prepare your soil."
    elif season == "Summer":
        return "Water your plants early in the morning to avoid evaporation."
    elif season == "Autumn":
        return "Time to harvest and clear away dead plants."
    elif season == "Winter":
        return "Protect your plants from frost and reduce watering."
    else:
        return "Please enter a valid season."


def get_monthly_tip(month):
    """Return a gardening tip based on the given month."""
    if month == "October":
        return "October tip: Start planting summer vegetables like tomatoes."
    elif month == "January":
        return "January tip: Prune fruit trees while they are dormant."
    else:
        return "No specific tip available for this month yet."


# Run the app
display_welcome_message()
print(get_seasonal_advice(season))
print(get_monthly_tip(month))
print("Thank you for using the Garden Advice App!")