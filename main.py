from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import mysql.connector
from mysql.connector import Error
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="API Qualidade do Ar - Primavera",
    description="API para consultar dados de qualidade do ar",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuração com SSL para o Aiven
def get_db_config():
    config = {
        "host": os.getenv("MYSQL_HOST", "localhost"),
        "user": os.getenv("MYSQL_USER", "root"),
        "password": os.getenv("MYSQL_PASSWORD", ""),
        "database": os.getenv("MYSQL_DATABASE", "defaultdb"),
        "port": int(os.getenv("MYSQL_PORT", 3306)),
    }
    # SSL só é ativado em produção (quando a variável existir)
    ssl_ca = os.getenv("MYSQL_SSL_CA")
    if ssl_ca:
        config["ssl_ca"] = ssl_ca
        config["ssl_verify_cert"] = True
    return config

# Modelos Pydantic
class DadoTemperatura(BaseModel):
    temperatura: float
    umidade: Optional[float] = None
    data: str
    cidade: str

class RespostaQualidadeAr(BaseModel):
    cidade: str
    qualidade: str
    temperatura: float
    umidade: Optional[float] = None
    data: str

def conectar_banco():
    try:
        conexao = mysql.connector.connect(**get_db_config())
        return conexao
    except Error as e:
        print(f"Erro ao conectar ao banco: {e}")
        raise

def clasificar_qualidade_ar(temperatura: float) -> str:
    if temperatura < 10:
        return "Fria"
    elif temperatura < 15:
        return "Moderada"
    elif temperatura < 25:
        return "Boa"
    elif temperatura < 30:
        return "Quente"
    else:
        return "Muito Quente"

@app.get("/")
async def raiz():
    return {
        "mensagem": "API Qualidade do Ar",
        "endpoints": [
            "/cidades",
            "/qualidade-ar?cidade=Primavera",
            "/historico?cidade=Primavera",
            "/ultimos-dados?cidade=Primavera&limite=10",
            "/media-temperatura?cidade=Primavera",
            "/health",
            "/docs"
        ]
    }

@app.get("/cidades")
async def listar_cidades():
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT DISTINCT cidade FROM localizacao ORDER BY cidade")
        resultados = cursor.fetchall()
        cursor.close()
        conexao.close()
        cidades = [r['cidade'] for r in resultados]
        return {"total": len(cidades), "cidades": cidades}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Erro no banco: {str(e)}")

@app.get("/qualidade-ar", response_model=RespostaQualidadeAr)
async def obter_qualidade_ar_atual(cidade: str = "Primavera"):
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        query = """
            SELECT da.temperatura, da.umidade, da.data_hora, loc.cidade 
            FROM dados_ar da
            JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
            JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
            WHERE loc.cidade = %s 
            ORDER BY da.data_hora DESC 
            LIMIT 1
        """
        cursor.execute(query, (cidade,))
        resultado = cursor.fetchone()
        cursor.close()
        conexao.close()
        if not resultado:
            raise HTTPException(status_code=404, detail=f"Nenhum dado encontrado para {cidade}")
        return {
            "cidade": resultado['cidade'],
            "temperatura": float(resultado['temperatura']),
            "umidade": float(resultado.get('umidade')) if resultado.get('umidade') else None,
            "data": str(resultado['data_hora']),
            "qualidade": clasificar_qualidade_ar(float(resultado['temperatura']))
        }
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Erro no banco: {str(e)}")

@app.get("/historico")
async def obter_historico(cidade: str = "Primavera"):
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        query = """
            SELECT da.temperatura, da.umidade, da.data_hora, loc.cidade 
            FROM dados_ar da
            JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
            JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
            WHERE loc.cidade = %s 
            ORDER BY da.data_hora DESC
        """
        cursor.execute(query, (cidade,))
        resultados = cursor.fetchall()
        cursor.close()
        conexao.close()
        if not resultados:
            raise HTTPException(status_code=404, detail=f"Nenhum dado encontrado para {cidade}")
        dados_formatados = [
            {
                "temperatura": float(r['temperatura']),
                "umidade": float(r.get('umidade')) if r.get('umidade') else None,
                "data": str(r['data_hora']),
                "qualidade": clasificar_qualidade_ar(float(r['temperatura']))
            }
            for r in resultados
        ]
        return {"cidade": cidade, "total_registros": len(dados_formatados), "dados": dados_formatados}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Erro no banco: {str(e)}")

@app.get("/ultimos-dados")
async def obter_ultimos_dados(cidade: str = "Primavera", limite: int = 10):
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        query = """
            SELECT da.temperatura, da.umidade, da.data_hora, loc.cidade 
            FROM dados_ar da
            JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
            JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
            WHERE loc.cidade = %s 
            ORDER BY da.data_hora DESC 
            LIMIT %s
        """
        cursor.execute(query, (cidade, limite))
        resultados = cursor.fetchall()
        cursor.close()
        conexao.close()
        if not resultados:
            raise HTTPException(status_code=404, detail="Nenhum dado encontrado")
        dados_formatados = [
            {
                "temperatura": float(r['temperatura']),
                "umidade": float(r.get('umidade')) if r.get('umidade') else None,
                "data": str(r['data_hora']),
                "qualidade": clasificar_qualidade_ar(float(r['temperatura']))
            }
            for r in resultados
        ]
        return {"cidade": cidade, "registros": len(dados_formatados), "dados": dados_formatados}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Erro no banco: {str(e)}")

@app.get("/media-temperatura")
async def obter_media_temperatura(cidade: str = "Primavera"):
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        query = """
            SELECT AVG(da.temperatura) as media, MIN(da.temperatura) as minima, 
                   MAX(da.temperatura) as maxima, COUNT(*) as total_registros
            FROM dados_ar da
            JOIN qualidade_ar qa ON da.id_dados = qa.id_dados
            JOIN localizacao loc ON qa.id_localizacao = loc.id_localizacao
            WHERE loc.cidade = %s
        """
        cursor.execute(query, (cidade,))
        resultado = cursor.fetchone()
        cursor.close()
        conexao.close()
        if not resultado or resultado['media'] is None:
            raise HTTPException(status_code=404, detail=f"Nenhum dado encontrado para {cidade}")
        return {
            "cidade": cidade,
            "total_registros": resultado['total_registros'],
            "media": round(float(resultado['media']), 2),
            "minima": round(float(resultado['minima']), 2),
            "maxima": round(float(resultado['maxima']), 2)
        }
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Erro no banco: {str(e)}")

@app.get("/health")
async def health_check():
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()  # Ler o resultado
        cursor.close()
        conexao.close()
        return {"status": "ok", "banco_de_dados": "conectado"}
    except Exception as e:
        return {"status": "erro", "detalhes": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000)