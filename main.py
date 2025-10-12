# Declaring Variables and Identifying Data Types
from pyscript import display
restaurant_name = 'Olive Garden'  # String
owner_name = 'Darden Restaurants'  # String
year_established = 1982  # Integer
popular_item_price = 1500  # Integer
has_delivery = True  # Boolean

product_names = ['Tour of Italy', 'Chicken Parmigiana', 'Lasagna Classico']  # List

business_hours = '10:00-21:00'  # String

menu_prices = {
    'Tour of Italy': 1500,
    'Chicken Parmigiana': 695,
    'Lasagna Classico': 750,
    'Shrimp Scampi': 795,
    'Fettuccine Alfredo': 645
}  # Dictionary

common_allergens = ['Dairy', 'Gluten', 'Shellfish']  # List

tax_rate = 0.08  # Float

display(restaurant_name, target="restaurant_name")
display(owner_name, target="owner_name")
display(year_established, target="year_established")
display(business_hours, target="business_hours")

display(f"₱{menu_prices['Tour of Italy']}", target="tour_price")
display(f"₱{menu_prices['Chicken Parmigiana']}", target="chicken_price")
display(f"₱{menu_prices['Lasagna Classico']}", target="lasagna_price")
display(f"₱{menu_prices['Shrimp Scampi']}", target="shrimp_price")
display(f"₱{menu_prices['Fettuccine Alfredo']}", target="fettucine_price")