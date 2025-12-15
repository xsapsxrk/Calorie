# import pymysql

# try:
#     conn = pymysql.connect(
#         host="sapsx",
#         user="root",
#         password="Sap243s!9",
#         database="healthy_food_db"
#     )
#     print("✅ Connection successful!")
#     conn.close()
# except Exception as e:
#     print("❌ Connection failed:", e)

import pymysql

try:
    conn = pymysql.connect(
        host="localhost",        # ✅ correct
        user="root",             # ✅ correct user
        password="Sap243s!9",     # ✅ correct password
        database="healthy_food_db",
        port=3306
    )
    print("✅ Connection successful!")
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)

