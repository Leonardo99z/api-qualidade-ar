import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1212",
    database="ar"
)

cursor = conn.cursor()

tabelas = ['dados_ar', 'qualidade_ar', 'localizacao', 'relatorio', 'sensor']

for tabela in tabelas:
    print(f"\n📊 Tabela: {tabela}")
    cursor.execute(f"DESCRIBE {tabela};")
    colunas = cursor.fetchall()
    for col in colunas:
        print(f"   - {col[0]} ({col[1]})")

cursor.close()
conn.close()
