# 🌍 API Qualidade do Ar

Uma API REST desenvolvida em FastAPI para consultar dados de qualidade do ar de cidades brasileiras, com integração ao MySQL.

## 🚀 Funcionalidades

- 📊 **Dados atuais**: Qualidade do ar em tempo real
- 📈 **Histórico completo**: Dados históricos de temperatura e umidade
- 📋 **Últimos registros**: Consulta dos dados mais recentes
- 📊 **Estatísticas**: Média, mínima e máxima de temperatura
- 🏙️ **Múltiplas cidades**: Suporte a diferentes cidades
- 🔍 **Documentação interativa**: Swagger UI em `/docs`

## 🛠️ Tecnologias

- **Backend**: FastAPI (Python)
- **Banco de Dados**: MySQL
- **ORM**: mysql-connector-python
- **Deploy**: Render
- **Documentação**: Swagger/OpenAPI

## 📦 Instalação e Execução

### Pré-requisitos

- Python 3.8+
- MySQL Server
- Git

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/api-qualidade-ar.git
cd api-qualidade-ar
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o banco de dados

Edite o arquivo `.env` com suas credenciais do MySQL:

```env
MYSQL_HOST=localhost
MYSQL_USER=seu_usuario
MYSQL_PASSWORD=sua_senha
MYSQL_DATABASE=seu_banco
MYSQL_PORT=3306
```

### 5. Execute a aplicação

```bash
python main.py
```

A API estará disponível em: `http://localhost:8000`

## 📚 Documentação da API

### Endpoints Principais

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Lista todos os endpoints disponíveis |
| GET | `/cidades` | Lista cidades disponíveis |
| GET | `/qualidade-ar?cidade=Primavera` | Dados atuais de qualidade do ar |
| GET | `/historico?cidade=Primavera` | Histórico completo |
| GET | `/ultimos-dados?cidade=Primavera&limite=10` | Últimos registros |
| GET | `/media-temperatura?cidade=Primavera` | Estatísticas de temperatura |
| GET | `/health` | Status da API e banco |

### Exemplos de Uso

#### Dados atuais
```bash
curl "http://localhost:8000/qualidade-ar?cidade=Primavera"
```

#### Histórico
```bash
curl "http://localhost:8000/historico?cidade=Primavera"
```

#### Últimos 5 registros
```bash
curl "http://localhost:8000/ultimos-dados?cidade=Primavera&limite=5"
```

## 🗄️ Estrutura do Banco

### Tabelas

- `dados_ar`: Dados de sensores (temperatura, umidade, data)
- `qualidade_ar`: Classificação da qualidade do ar
- `localizacao`: Informações das cidades
- `sensor`: Dados dos sensores
- `relatorio`: Relatórios gerados

### Relacionamentos

```
dados_ar → qualidade_ar → localizacao
```

## 🚀 Deploy no Render

### 1. Backend

1. Acesse [Render Dashboard](https://dashboard.render.com)
2. Crie um novo **Web Service**
3. Conecte seu repositório GitHub
4. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Environment**: Python 3.x
5. Adicione as variáveis de ambiente do MySQL

### 2. Banco de Dados

Para produção, use:
- **PlanetScale** (MySQL compatível, gratuito)
- **Railway** (MySQL incluído)
- **AWS RDS** ou **Google Cloud SQL**

## 📁 Estrutura do Projeto

```
api-qualidade-ar/
├── main.py                 # Arquivo principal da API
├── requirements.txt        # Dependências Python
├── .env                    # Variáveis de ambiente (não commitar)
├── .gitignore             # Arquivos ignorados pelo Git
├── README.md              # Documentação
└── scripts/               # Scripts auxiliares
    ├── debug_datas.py
    ├── listar_cidades.py
    ├── listar_colunas.py
    ├── listar_tabelas.py
    └── verificar_datas.py
```

## 🧪 Testes

Execute os scripts na pasta `scripts/` para testar a conexão e estrutura do banco:

```bash
python scripts/listar_tabelas.py
python scripts/listar_cidades.py
python scripts/verificar_datas.py
```

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👨‍💻 Autor

**Seu Nome**
- GitHub: [@seu-usuario](https://github.com/seu-usuario)
- LinkedIn: [Seu LinkedIn](https://linkedin.com/in/seu-perfil)

## 🙏 Agradecimentos

- FastAPI por ser uma framework incrível
- MySQL pela robustez
- Render pela plataforma de deploy
- Comunidade open source

---

⭐ **Dê uma estrela se este projeto te ajudou!**

```bash
uvicorn app:app --reload
```

A API estará disponível em: **http://localhost:8000**

## 📚 Endpoints Disponíveis

### 1. **GET /qualidade-ar**
Retorna os dados mais recentes de Primavera.

**Resposta:**
```json
{
  "cidade": "Primavera",
  "temperatura": 25.5,
  "umidade": 65,
  "data": "2026-03-25 14:30:00",
  "qualidade": "Boa"
}
```

### 2. **GET /ultimos-dados**
Retorna os últimos 10 registros (ou conforme parâmetro).

**Parâmetro:** `?limite=20`

### 3. **GET /historico**
Retorna histórico dos últimos 30 dias (ou conforme parâmetro).

**Parâmetro:** `?dias=60`

### 4. **GET /media-temperatura**
Calcula média, mínima e máxima de temperatura.

**Parâmetro:** `?dias=7`

### 5. **GET /health**
Verifica se a API está funcionando.

### 6. **GET /docs**
Documentação interativa (Swagger UI).

## 🔗 Como Integrar com Lovable

No Lovable, use URLs assim:

```
http://localhost:8000/qualidade-ar
http://localhost:8000/ultimos-dados
http://localhost:8000/historico?dias=30
```

## 📝 Estrutura do Banco de Dados

Sua tabela deve ter estas colunas (no mínimo):

```sql
CREATE TABLE sua_tabela (
    id INT AUTO_INCREMENT PRIMARY KEY,
    temperatura DECIMAL(5,2),
    umidade DECIMAL(5,2),
    data DATETIME DEFAULT CURRENT_TIMESTAMP,
    cidade VARCHAR(100)
);
```

## ⚙️ Personalização

### Mudar a Classificação de Qualidade

Edite a função `clasificar_qualidade_ar()` no `app.py` para adicionar mais índices.

### Adicionar Mais Endpoints

Copie o padrão dos endpoints existentes e adapte conforme necessário.

## 🐛 Troubleshooting

**Erro: "Nenhum dado encontrado"**
- Verifique se há dados na tabela para "Primavera"
- Verifique o nome correto da tabela

**Erro: "Erro ao conectar ao banco"**
- Verifique credenciais no `.env`
- Certifique-se que MySQL está rodando
- Verifique se o banco/tabela existem

**CORS Error no Lovable**
- Já está configurado para aceitar todas as origens. Se tiver problemas, pode especificar o domínio do Lovable.

## 📡 Próximos Passos

1. Ajuste o arquivo `.env` com suas credenciais ✅
2. Atualize `sua_tabela` com o nome real da tabela
3. Rode `python app.py`
4. Teste em http://localhost:8000/docs
5. Integre com Lovable usando os URLs dos endpoints
