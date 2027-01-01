# 8-16. Imports
# Import the same function in five ways, and call it each time.
# Normally you choose one way, and put it at the top of the file.

# 1. Import the whole module
import city_functions
print(city_functions.city_country("santiago", "chile"))

# 2. Import one function
from city_functions import city_country
print(city_country("cairo", "egypt"))

# 3. Import one function, and give it a short name
from city_functions import city_country as cc
print(cc("tokyo", "japan"))

# 4. Import the whole module, and give it a short name
import city_functions as cf
print(cf.city_country("lima", "peru"))

# 5. Import every function (avoid this in real programs)
from city_functions import *
print(city_country("oslo", "norway"))

# OUTPUT
# Santiago, Chile
# Cairo, Egypt
# Tokyo, Japan
# Lima, Peru
# Oslo, Norway
