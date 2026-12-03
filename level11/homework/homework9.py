# 9)შექმენი ფუნქცია calculate_total(product_name, price, quantity).

# ფუნქციას გადაეცემა:
# - პროდუქტის სახელი;
# - ერთი პროდუქტის ფასი;
# - პროდუქტის რაოდენობა.
# ფუნქციამ უნდა:
# 1. გამოთვალოს გადასახდელი თანხა.
# 2. დაბეჭდოს პროდუქტის სახელი.
# 3. დაბეჭდოს პროდუქტის რაოდენობა.
# 4. დაბეჭდოს საბოლოო გადასახდელი თანხა.
# მაგალითად:
# calculate_total("Laptop", 1500, 2)



# შედეგი:   
# Product: Laptop
# Quantity: 2
# Total price: 3000

def calculate_total(product_name,price,quantity):
    print(price * quantity)
    print(product_name)
    print(quantity)
    print(price)
calculate_total("dell",10,100)