import mysql.connector
from datetime import datetime

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1212",
    database="ar"
)

cursor = conn.cursor()

# Verificar data do servidor MySQL
cursor.execute("SELECT NOW();")
resultado = cursor.fetchone()
print(f"⏰ Data/Hora do servidor MySQL: {resultado[0]}")

# Contar registros sem filtro de data
cursor.execute("""
    SELECT COUNT(*) FROM dados_ar da
    JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
    JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
    WHERE loc.cidade = 'Primavera';
""")
total = cursor.fetchone()[0]
print(f"📊 Total de registros para Primavera: {total}")

# Testar com data fixa
cursor.execute("""
    SELECT COUNT(*) FROM dados_ar da
    JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
    JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
    WHERE loc.cidade = 'Primavera'
    AND da.data_hora >= '2024-01-01';
""")
total_2024 = cursor.fetchone()[0]
print(f"📊 Registros desde 2024-01-01: {total_2024}")

# Testar média sem filtro de data
cursor.execute("""
    SELECT AVG(da.temperatura) as media
    FROM dados_ar da
    JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
    JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
    WHERE loc.cidade = 'Primavera';
""")
media = cursor.fetchone()[0]
print(f"🌡️ Temperatura média (sem filtro): {media}")

cursor.close()
conn.close()
