# 11-1. City, Country & 11-2. Population

from city_functions import get_city_country

def test_city_country():
    """Does a simple city and country pair work?"""
    formatted_name = get_city_country('santiago', 'chile')
    assert formatted_name == 'Santiago, Chile'

def test_city_country_population():
    """Can I include a population argument?"""
    formatted_name = get_city_country('santiago', 'chile', population=5000000)
    assert formatted_name == 'Santiago, Chile - population 5000000'
