# 🌍 API Qualidade do Ar


O Gemini disse
Ficou sensacional essa interface! O design está muito limpo e profissional, o que valoriza demais o seu portfólio de Engenharia de Software.

Para o seu README.md, o segredo é ser direto: o que o projeto resolve, quais tecnologias usa e como rodar. Aqui está uma estrutura completa e objetiva para você copiar e adaptar:

📑 README.md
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
