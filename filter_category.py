
import mysql.connector

def run():
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Sowju@123',
        database='food_ordering'
    )

    cur = connection.cursor()

    print("======Filter By Category======")
    print("1. Indian")
    print("2. Chinese")
    print("3. Fast Food")
    print("4. Snacks")
    print("5. Cold Drinks")

    ch = int(input("Enter your choice: "))

    categories = {
        1: "Indian",
        2: "Chinese",
        3: "Fast Food",
        4: "Snacks",
        5: "Cold Drinks"
    }

    if ch in categories:
        cur.execute(
            "SELECT * FROM food_items WHERE category=%s",
            (categories[ch],)
        )

        data = cur.fetchall()

        if data:
            print(f"{'Food':<15} Price")
            for items in data:
                print(f"{items[1]:<15} Rs {items[2]}")
        else:
            print("No food found in this category")
    else:
        print("Invalid choice")

    cur.close()
    connection.close()
