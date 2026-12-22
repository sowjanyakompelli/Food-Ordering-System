import mysql.connector

def run(user_id):
    cart = []

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sowju@123",
        database="food_ordering"
    )

    cur = connection.cursor()

    while True:
        print("======== CUSTOMER PANEL ========")
        print("1. View Menu")
        print("2. Filter by Category")
        print("3. Add to Cart")
        print("4. View Cart")
        print("5. Place Order")
        print("6. Track Order")
        print("7. Order History")
        print("8. Logout")

        ch = int(input("Enter your choice: "))

        if ch == 1:
            cur.execute("SELECT * FROM food_items")
            items = cur.fetchall()

            for i in items:
                print(i)

        elif ch == 2:
            import filter_category
            filter_category.run()

        elif ch == 3:
            cur.execute("SELECT * FROM food_items")
            items = cur.fetchall()

            for i in items:
                print(i[0], i[1], i[2])

            food_id = int(input("Enter food ID: "))
            quantity = int(input("Enter quantity: "))

            cur.execute(
                "SELECT food_name, price FROM food_items WHERE food_id=%s",
                (food_id,)
            )

            food = cur.fetchone()

            if food and quantity > 0:
                total = food[1] * quantity
                cart.append((food_id, food[0], quantity, total))
                print("Item added to cart successfully!")
            else:
                print("Invalid food ID or quantity")

        elif ch == 4:
            if cart:
                print("======= YOUR CART =======")
                grand_total = 0

                for item in cart:
                    print(item[1], item[2], "Rs", item[3])
                    grand_total += item[3]

                print("Grand Total:", grand_total)
            else:
                print("Your cart is empty")

        elif ch == 5:
            if cart:
                for item in cart:
                    cur.execute(
                        """INSERT INTO orders
                        (food_id, food_name, quantity, total_bill, user_id)
                        VALUES (%s, %s, %s, %s, %s)""",
                        (item[0], item[1], item[2], item[3], user_id)
                    )

                connection.commit()
                print("Order placed successfully!")
                cart.clear()
            else:
                print("Your cart is empty. Add items first.")

        elif ch == 6:
            order_id = int(input("Enter your Order ID: "))

            cur.execute(
                "SELECT * FROM orders WHERE order_id=%s AND user_id=%s",
                (order_id, user_id)
            )

            order = cur.fetchone()

            if order:
                print("======= ORDER DETAILS =======")
                print("Order ID:", order[0])
                print("Food Name:", order[2])
                print("Quantity:", order[3])
                print("Total Bill:", order[4])
                print("Order Date:", order[5])
                print("Order Status:", order[6])
            else:
                print("Order not found")

        elif ch == 7:
            print("======= ORDER HISTORY =======")

            cur.execute(
                "SELECT * FROM orders WHERE user_id=%s ORDER BY order_id DESC",
                (user_id,)
            )

            orders = cur.fetchall()

            if orders:
                for order in orders:
                    print("Order ID:", order[0])
                    print("Food ID:", order[1])
                    print("Food Name:", order[2])
                    print("Quantity:", order[3])
                    print("Total Bill:", order[4])
                    print("Order Date:", order[5])
                    print("Order Status:", order[6])
                    print("------------------------")
            else:
                print("No previous orders found")

        elif ch == 8:
            print("Thank you for using our Food Ordering System!")
            break

        else:
            print("Invalid choice. Please try again.")

    cur.close()
    connection.close()