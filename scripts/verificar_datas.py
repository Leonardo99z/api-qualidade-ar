import mysql.connector
from datetime import datetime, timedelta

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1212",
    database="ar"
)

cursor = conn.cursor()

# Ver datas dos dados
cursor.execute("""
    SELECT MIN(da.data_hora) as data_mais_antiga, MAX(da.data_hora) as data_mais_recente
    FROM dados_ar da
    JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
    JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
    WHERE loc.cidade = 'Primavera';
""")
resultado = cursor.fetchone()

print("📅 Intervalo de datas dos dados:")
print(f"   Data mais antiga: {resultado[0]}")
print(f"   Data mais recente: {resultado[1]}")

# Testar a query de media-temperatura
print("\n🔍 Testando query de média de temperatura (últimos 7 dias):")
cursor.execute("""
    SELECT AVG(da.temperatura) as media, MIN(da.temperatura) as minima, 
           MAX(da.temperatura) as maxima,
           COUNT(*) as registros
    FROM dados_ar da
    JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
    JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
    WHERE loc.cidade = 'Primavera'
    AND da.data_hora >= DATE_SUB(NOW(), INTERVAL 7 DAY);
""")
res = cursor.fetchone()
print(f"   Média: {res[0]}")
print(f"   Mínima: {res[1]}")
print(f"   Máxima: {res[2]}")
print(f"   Registros encontrados: {res[3]}")

cursor.close()
conn.close()
