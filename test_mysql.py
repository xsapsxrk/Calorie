import pymysql

try:
    conn = pymysql.connect(
        host="localhost",
        user="sapsx",
        password="Sap243s!9",
        database="healthy_food_db",
        port=3306
    )
    print("✅ PyMySQL connection successful")
    conn.close()
except Exception as e:
    print("❌ PyMySQL connection failed:", e)
