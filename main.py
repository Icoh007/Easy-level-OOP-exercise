from functions import Food, Electronic

product1 = Electronic(
    "Lamp",
    "US$5.50",
    "Elgin",
    "2 months"
)

product2 = Electronic(
    "Eletric Toaster",
    "US$95.00",
    "Electrolux",
    "6 months"
)

product3 = Electronic(
    "Samsung Galaxy S21 5G",
    "US$166.00",
    "Samsung",
    "12 months"
)

product4 = Electronic(
    "Headphone Sony WH-1000XM4",
    "US$199.99",
    "Sony",
    "18 months"
)

product5 = Electronic(
    "Dyson V11 Origin Cordless Vacuum",
    "US$599.99",
    "Dyson",
    "2 years"
)

product6 = Food(
    "Doritos",
    "US$2.99",
    "ElmaChips",
    4, 9, 2025
)

product7 = Food(
    "Sardine",
    "US$2.50",
    "King Oscar",
    12, 5, 2024
)

product8 = Food(
    "Kellogg's Corn Flakes",
    "US$4.98",
    "Kellogg's",
    24, 2, 2025
)

product9 = Food(
    "Coca-Cola",
    "US$1.50",
    "The Coca-Cola Company",
    30, 11, 2024
)

product10 = Food(
    "Nestlé Chocolate Bars",
    "US$40.00",
    "Nestlé",
    15, 7, 2025
)

products = [globals()[f"product{i}"] for i in range(1, 11)]

print()
for each_product in products:
    each_product.disp_info()