# 11-1. City, Country & 11-2. Population

def get_city_country(city, country, population=''):
    """Return a string of the form 'City, Country - population xxx'."""
    if population:
        full_name = f"{city.title()}, {country.title()} - population {population}"
    else:
        full_name = f"{city.title()}, {country.title()}"
    return full_name
