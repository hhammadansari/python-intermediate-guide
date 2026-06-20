from country import city_functions

def test_city_country():
    city = city_functions("jeddah", "saudi arabia")
    assert city == 'Jeddah, Saudi Arabia'

def test_city_country_population():
    city = city_functions("jeddah", "saudi arabia", 24000)
    assert city == 'Jeddah, Saudi Arabia - Population 24000'