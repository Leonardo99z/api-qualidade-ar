import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1212",
    database="ar"
)

cursor = conn.cursor()

# Ver cidades disponíveis
cursor.execute("SELECT DISTINCT cidade FROM localizacao;")
cidades = cursor.fetchall()

print("🏙️ Cidades disponíveis no banco:")
for cidade in cidades:
    print(f"   - {cidade[0]}")

# Ver dados de temperatura por cidade
print("\n📊 Dados de temperatura por cidade (últimos registros):")
cursor.execute("""
    SELECT DISTINCT loc.cidade, COUNT(*) as total_registros
    FROM dados_ar da
    JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
    JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
    GROUP BY loc.cidade;
""")
resultados = cursor.fetchall()
for resultado in resultados:
    print(f"   - {resultado[0]}: {resultado[1]} registros")

cursor.close()
conn.close()
