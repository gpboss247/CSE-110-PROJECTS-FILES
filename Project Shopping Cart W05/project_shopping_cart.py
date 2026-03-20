"""
Author = Onaimor Godspower
Program = Project Shopping Cart Complete Project

"""

# for creativity i added quantity tracking 
# i show quantity as (x3) next to item name 
# Calculates subtotal per item with simple multiplication



print("Welcome to Day Break Shopping Cart Program! ") 
print()

action = ""
cart_items = []
cart_prices = []
cart_quantities = []


# keep looping until user chooses to quit 
while action != "5":
    # display Day Break shopping menu
    print("Please select one of the following:") 
    print("1. Add item ")
    print("2. View cart ")
    print("3. Remove item ")
    print("4. Compute total ")
    print("5. Quit")

    action = input("Please enter an action: ")
    print()

    # add item
    if action == "1":
        item_name = input("What item would you like to add? ")
        item_price = float(input(f"What is the price of {item_name}? "))
        item_quantity = int(input(f"How many {item_name} would you like to add? "))

        cart_items.append(item_name)
        cart_prices.append(item_price)
        cart_quantities.append(item_quantity)

        print(f" {item_name} has been added to cart. ")

        # view cart  
    elif action == "2":
        print("The contents of the shopping cart are: ")
        for i in range (len(cart_items)):
            item_number = i + 1
            name = cart_items[i]
            price = cart_prices[i]
            quantity = cart_quantities[i]

            subtotal = price * quantity
            print(f"{item_number}. {name} (x{quantity}) - ${price:.2f} each - Subtotal: ${subtotal:.2f} ")
        print()    
    
        # remove item
    elif action == "3":
        print("The contents of the shopping cart are: ")

        for i in range(len(cart_items)):
            item_number = i + 1
            name = cart_items[i]
            price = cart_prices[i]
            quantity = cart_quantities[i]
            subtotal = price * quantity
            print(f"{item_number}. {name} (x{quantity}) - ${price:.2f} each - Subtotal: ${subtotal:.2f}")

        item_to_remove = int(input("Which item would you like to remove? "))

        # convert to 0 based index
        index = item_to_remove - 1

        # check validity
        if index >= 0 and index < len(cart_items):
            cart_items.pop(index)    
            cart_prices.pop(index)
            cart_quantities.pop(index)
            print("Item removed. ")
        else:
            print("Sorry this is not a valid item number.") 

        print()

    # compute total
    elif action == "4":
        total = 0 
    
        for i in range (len(cart_prices)):
            total = total + (cart_prices[i]*cart_quantities[i])
     
        print(f"The total price of the items in the shopping cart is ${total:.2f}")
        print()
        
    # quit
    elif action == "5":
        print("Thank you for your patronage. Goodbye and hope to see you again! ")

    # invalid choice
    else:
        print("That is not a valid option. please try again. ")
        print()



        


    













