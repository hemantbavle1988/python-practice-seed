def shopping_cart():

    items = ["Laptop", "Mouse", "Keyboard"]

    def show_items():
        for item in items:
            print(item)

    def total_items():
        return len(items)

    show_items()
    print("Total items:", total_items())

shopping_cart()