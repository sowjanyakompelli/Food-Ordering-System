
import mysql.connector

def main():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sowju@123",
        database="food_ordering"
    )

    cur = connection.cursor()

    print("======= FOOD ORDERING SYSTEM LOGIN =======")

    username = input("Enter username: ")
    password = input("Enter password: ")

    cur.execute(
        "SELECT user_id, role FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    user = cur.fetchone()

    if user:
        user_id = user[0]
        role = user[1]

        print("Login successful!")

        if role == "admin":
            import Admin_panel
            Admin_panel.run()
            # Admin panel will be connected in the next step.

        elif role == "customer":
            import customer_panel
            customer_panel.run(user_id)

        else:
            print("Invalid user role")

    else:
        print("Invalid username or password")

    cur.close()
    connection.close()


if __name__ == "__main__":
    main()
