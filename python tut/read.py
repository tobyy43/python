import sqlite3 

# connect to database 
conn = sqlite3.connect('customer.db')

# create a cursor 
c = conn.cursor()

# query database 
c.execute("SELECT * FROM users")
# fetch all results

print(c.fetchall())




conn.commit()
print("command executed successfully")

conn.close()
