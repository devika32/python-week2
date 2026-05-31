# SHOPPING CART SYSTEM
# A CLI based shopping cart that combines all 4 data structures
# Data Structures Used:
# - List → stores all items in the cart
# - Dictionary → stores item details (name, price, quantity)
# - Tuple → displays item summary
# - Set → stores unique categories
# Features:
# 1. Add item to cart (name, price, quantity, category)
# 2. View all items in cart
# 3. Remove item from cart
# 4. View total price
# 5. View unique categories
# 6. Quit


items={

}
cart=[]
category=set()
while(True):
    print("_______________SHOPPING CART______________________")
    print("1.ADD ITEM TO THE CART")
    print("2.VIEW ALL ITEMS IN THE CART")
    print("3.REMOVE ITEM FROM THE CART")
    print("4.VIEW TOTAL PRICE OF THE ITEMS IN THE CART")
    print("5.VIEW THE UNIQUE CATEGORIES FROM THE CART")
    print("6.QUIT")
    choice=input("ENTER YOUR CHOICE")
    if choice=="1":
        name=input("ENTER THE ITEM U WANT TO ADD TO THE CART")
        price=float(input("ENTER THE PRICE OF THE ITEM"))
        quantity=int(input("ENTER THE QUANTITY OF THE ITEM"))
        category_in=input("ENTER THE CATEGORY OF THE ITEM")
        items={
            "name":name,
            "price":price,
            "quantity":quantity
        }
        category.add(category_in)
        cart.append(items)
    elif choice == "2":
        for item in cart:
            details = (item["name"], item["price"], item["quantity"])
            print(f"Item: {details[0]}, Price: {details[1]}, Quantity: {details[2]}")
        
    elif choice=="3":
        name=input("ENTER THE ITEM WHICH U WANT TO REMOVE FROM THE CART")
        for item in cart:
            if item["name"] == name:
                cart.remove(item)
                print(f"{name} removed!")
                break
    elif choice=="4":
        total=0
        for item in cart:
            total+= item["price"] * item["quantity"]
        print(total)
    elif choice=="5":
        print(category)
    else:
        break

            


