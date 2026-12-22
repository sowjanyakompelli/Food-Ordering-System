import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sowju@123",
    database="food_ordering"
)
cur=connection.cursor()
cur.execute("select * from food_items")
foods=cur.fetchall()
print("========FOOD MENU========")
for food in foods:
    print(food[0],food[1],"Rs",food[2])
food_id=int(input("enter food id:"))
quantity=int(input("enter quantity:"))
cur.execute(
    "SELECT food_name,price FROM food_items WHERE food_id = %s",(food_id,)
)
selected_food=cur.fetchone()

if selected_food:
        food_name,price=selected_food
        total=price*quantity
        print("food:",food_name)
        print("quantity:",quantity)
        print("total bill:",total)
        sql=""" insert into orders(food_id,food_name,quantity,total_bill)VALUES(%s,%s,%s,%s)"""
        values=(food_id,food_name,quantity,total)
        cur.execute(sql,values)
        connection.commit()
        print("order placed successfully")
        
        
else:
        print("invalid food id")
cur.close()
connection.close()