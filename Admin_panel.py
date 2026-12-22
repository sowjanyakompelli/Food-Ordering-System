
import mysql.connector
def run():
    connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sowju@123",
    database="food_ordering"
    )
    cur = connection.cursor()
    while True:
        print("=====ADMIN PANEL=====")
        print("1.Dashboard")
        print("2.Manage Categories")
        print("3.Manage Food Items")
        print("4.View Orders")
        print("5.Kitchen Queue")
        print("6.Reports")
        print("7.Manage Users")
        print("8.Update Order Status:")
        print("9.Logout")
        a=int(input("enter your choice:"))
        if a==1:
            print("===Dashboard===")
            print("1.Total Food Items")
            print("2.Total Orders")
            print("3.Total Sales")
            print("4.Total Users")
            b=int(input("enter your choice:"))
            if b==1:
                cur.execute("select count(*) from food_items")
                total=cur.fetchone()
                print("Total Food Items:",total[0])
            elif b==2:
                cur.execute("select count(*) from orders")
                total=cur.fetchone()
                print("Total Orders:",total[0])
            elif  b==3:
                cur.execute("SELECT SUM(total_bill) FROM orders;")
                total=cur.fetchone()
                print("Total Sales:",total[0])
            elif b==4:
                cur.execute("select count(*) from users;")
                total=cur.fetchone()
                print("Total Users:",total[0])
            else:
                print("Invalid choice")
        elif a==2:
            print("===MANAGE CATEGORIES===")
            print("1.View categories")
            print("2.Add category")
            print("3.Update Category")
            print("4.Delete Category")
            print("5.Back to Admin Panel")
            c=int(input("enter  your choice:"))
            if c==1:
                cur.execute("SELECT  category_name FROM categories")
                total=cur.fetchall()
                for i in total:
                    print("View  Category:",i[0])
            elif c==2:
                category=input("enter new category")
                cur.execute("insert into categories(category_name)values(%s)",(category,))
                connection.commit()
                print("Category added successfully")
                
            elif c==3:
                old_category=input("enter old category :")
                new_category=input("enter new category:")
                cur.execute("update categories set category_name=%s where category_name=%s",(new_category,old_category))
                connection.commit()
                if cur.rowcount>0:
                    print("Category updated successfully")
                else:
                    print("category not found")
            elif c==4:
                category=input("which category do you want to delete")
                cur.execute("delete from categories where category_name=%s",(category,) )
                connection.commit()
                if cur.rowcount>0:
                    print("Category Deleted successfully")
                else:
                    print("Category not found")
            elif c==5:
                print("Returning to Admin panel")
            else:
                print("Invalid choice")
        elif a==3:
            print("=== MANAGE FOOD ITEMS===")
            print("1.View Food Items")
            print("2.Add Food Items")
            print("3.Update Food Item")
            print("4.Delete Food Item")
            print("5.Back to Admin Panel")
            d=int(input("enter your choice:")) 
            if d==1:
                cur.execute("select * from food_items")
                food=cur.fetchall()
                for i in food:
                    print(i)
            elif d==2:
                food_name=(input("enter food name:"))
                price=float(input("enter price:"))
                category=(input("enter category:"))
                cur.execute("insert into food_items (food_name,price,category)values(%s,%s,%s)",(food_name,price,category))
                connection.commit()
                print("Food Item Added Successfully")
            elif d==3:
                food_id=int(input("enter food_id:"))
                new_food_name=input("enter new food name:")
                new_price=int(input("enter new price:"))
                cur.execute("update food_items set food_name=%s,price=%s where food_id=%s",(new_food_name,new_price,food_id))
                connection.commit()
                if cur.rowcount>0:
                    print("food item updated successfully")
                else:
                    print("food name is not found")
            elif d==4:
                food_id=int(input("enter food_id:"))
                cur.execute("delete from food_items where food_id=%s",(food_id,) )
                connection.commit()
                if cur.rowcount>0:
                    print("food item Deleted successfully")
                else:
                    print("food item not found")
            elif d==5:
                print("Returning to Admin panel")
        elif a==4:
            print("====")
            cur.execute("select * from orders")
            orders=cur.fetchall()
            print(f"{'Order ID':<10} {'Food ID':<10} {'Food Name':<15} {'Quantity':<10} {'Total Bill':<12} {'Order Date'}")
            print("-" * 90)
            for i in orders:
                print(f"{i[0]:<10} {i[1]:<10} {i[2]:<15} {i[3]:<10} {i[4]:<12} {i[5]}")               
        elif a==5:     
            print("===== KITCHEN QUEUE =====")
            cur.execute("SELECT order_id, food_id, food_name, quantity, order_status FROM orders") 
            orders = cur.fetchall()

            print("Order ID   Food ID   Food Name   Quantity   Status")
            print("------------------------------------------")

            for i in orders:
                print(i[0], i[1], i[2], i[3], i[4])
        elif a==6:
            print("===== REPORTS =====")
            cur.execute("SELECT SUM(quantity) FROM orders")
            total = cur.fetchone()
            print("Total Food Items Sold:", total[0])
            cur.execute("""
            SELECT food_name, SUM(quantity) AS total_quantity
            FROM orders
            GROUP BY food_name
            ORDER BY total_quantity DESC
            LIMIT 1
            """)
            most_ordered = cur.fetchone()
            print("Most Ordered Food:", most_ordered[0])
            print("Total Quantity:", most_ordered[1])
        elif a==7:
            print("===== MANAGE USERS =====")
            print("1. View Users")
            print("2. Add User")
            print("3. Update User")
            print("4. Delete User")
            print("5. Back to Admin Panel")

            e=int(input("Enter your choice:"))

            if e==1:
                cur.execute("SELECT * FROM users")
                users=cur.fetchall()

                print("User ID | Username | Role")
                for i in users:
                    print(i[0], i[1], i[3])

            elif e==2:
                username=input("Enter username:")
                password=input("Enter password:")
                role=input("Enter role:")

                cur.execute(
                "INSERT INTO users (username,password,role) VALUES (%s,%s,%s)",
                (username,password,role)
                )
                connection.commit()
                print("User added successfully")

            elif e==3:
                user_id=int(input("Enter user ID:"))
                new_username=input("Enter new username:")
                new_password=input("Enter new password:")
                new_role=input("Enter new role:")

                cur.execute(
                "UPDATE users SET username=%s,password=%s,role=%s WHERE user_id=%s",
                (new_username,new_password,new_role,user_id)
                )
                connection.commit()

                if cur.rowcount>0:
                    print("User updated successfully")
                else:
                    print("User not found")

            elif e==4:
                user_id=int(input("Enter user ID:"))
                cur.execute("DELETE FROM users WHERE user_id=%s",(user_id,))
                connection.commit()

                if cur.rowcount>0:
                    print("User deleted successfully")
                else:
                    print("User not found")

            elif e==5:
                print("Returning to Admin Panel")

            else:
                print("Invalid choice")
        elif a == 8:
            order_id = int(input("Enter Order ID: "))

            print("1. Pending")
            print("2. Preparing")
            print("3. Delivered")

            status_choice = int(input("Select Status: "))

            if status_choice == 1:
                status = "Pending"
            elif status_choice == 2:
                status = "Preparing"
            elif status_choice == 3:
                status = "Delivered"
            else:
                print("Invalid choice")
                status = None

            if status:
                cur.execute(
                "UPDATE orders SET order_status=%s WHERE order_id=%s",
                (status, order_id)
                )
            connection.commit()

            if cur.rowcount > 0:
                print("Order status updated successfully!")
            else:
                print("Order ID not found")
        elif a==9:
            print("Admin logged out successfully")
            break
    cur.close()
    connection.close()           
            
            
                
        
                    
                    

            
                
                