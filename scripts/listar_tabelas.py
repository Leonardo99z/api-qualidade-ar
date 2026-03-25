import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1212",
    database="ar"
)

cursor = conn.cursor()
cursor.execute("SHOW TABLES;")
tabelas = cursor.fetchall()

print("Tabelas no banco 'ar':")
for tabela in tabelas:
    print(f"  - {tabela[0]}")

cursor.close()
conn.close()
