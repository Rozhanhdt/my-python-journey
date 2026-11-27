# 8-17. Styling Functions
# Three programs from this chapter following PEP 8 guidelines:
# - Descriptive function names (snake_case)
# - Docstrings for every function
# - Two blank lines between functions
# - No space around default parameter equal sign (size='large')
# - Lines under 79 characters


def describe_city(city, country='Iceland'):
    """Describe a city and its country."""
    print(f"{city.title()} is in {country.title()}.")


def city_country(city, country):
    """Return a string like 'Santiago, Chile'."""
    return f"{city.title()}, {country.title()}"


def make_sandwich(*items):
    """Summarize the sandwich being ordered."""
    print("\nMaking a sandwich with the following items:")
    for item in items:
        print(f"- {item}")


# Test calls
describe_city('reykjavik')
print(city_country('santiago', 'chile'))
make_sandwich('turkey', 'cheese', 'lettuce')
