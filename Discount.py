price_list = []

while True:
    object_name = input("Enter the object name: ")
    price = int(input("Enter the price: "))
    
    if price >= 50000:
        discount = 0.2
    elif 20000 <= price < 50000:
        discount = 0.1
    else:
        discount = 0

    final_price = price * (1 - discount)

    price_list.append((object_name, price, final_price))

    print(price_list)
