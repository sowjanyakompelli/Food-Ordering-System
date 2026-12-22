import mysql.connector
connection=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Sowju@123',
    database='food_ordering'
)
cur=connection.cursor()
cur.execute('select * from  food_items')
data=cur.fetchall()
for item in data:
    print("id:",item[0])
    print("food name:",item[1])
    print("prince:",item[2])
    print("category:",item[3])
    print("------------------")
    
cur.close()
connection.close
