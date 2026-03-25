# 🌍 API Qualidade do Ar

🌬️ AirWatch - Monitoramento de Qualidade do Ar (Primavera-PA)
O AirWatch é uma plataforma de monitoramento ambiental desenvolvida para acompanhar em tempo real os indicadores de temperatura, umidade e qualidade do ar na cidade de Primavera, Pará. O projeto foi concebido no contexto do curso de Engenharia de Software, unindo persistência de dados relacional com uma interface moderna e intuitiva.

🔗 Acesse o Dashboard: https://air-wise-glow.lovable.app/

🚀 Funcionalidades
Monitoramento Real-time: Exibição imediata de temperatura e umidade.

Análise Estatística: Cálculo automático de médias, mínimas e máximas.

Histórico de Registros: Tabela detalhada com os últimos dados coletados.

Visualização de Dados: Gráficos dinâmicos que mostram a tendência climática dos últimos dias.

Classificação de Qualidade: Indicadores visuais sobre a condição térmica (Ex: Quente, Agradável).

🛠️ Tecnologias Utilizadas
Interface & Front-end
Lovable (React + Tailwind CSS): Para a criação de uma interface responsiva e componentes de UI modernos.

Lucide React: Para a iconografia do sistema.

Recharts: Para a renderização dos gráficos de linha e área.

Back-end & Banco de Dados
MySQL (Aiven Cloud): Banco de dados relacional hospedado na nuvem para garantir persistência e alta disponibilidade.

Python: Utilizado na lógica de integração e processamento de dados (Back-end).

Render: Plataforma utilizada para o deploy do Web Service.

🏗️ Arquitetura do Projeto
O projeto segue o modelo de comunicação entre serviços na nuvem:

Dados: Armazenados no MySQL no Aiven.

API/Back-end: Processa as requisições e faz a ponte com o banco.

Front-end: Consome os dados e apresenta os gráficos de forma visual para o usuário final.

## ⚙️ Como rodar o projeto (Local)

1. Clone o repositório: `git clone https://github.com/seu-usuario/air-watch.git`
2. Instale as dependências: `pip install -r requirements.txt`
3. Configure as variáveis de ambiente (`.env`) com suas credenciais do Aiven/MySQL.
4. Execute o back-end: `python app.py`

## 👨‍💻 Sobre o Autor

<table border="0">
  <tr>
    <td>
      <strong>Leonardo Ramos</strong><br>
      🎓 <strong>Engenheiro de Software</strong><br>
      🏛️ <strong>Universidade do Estado do Pará (UEPA)</strong><br>
    </td>
  </tr>
</table>

### 🌐 Conecte-se comigo
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/leonardo-ramos-01a625364)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Leonardo99z)











