# 🍽️ Zomato Restaurants Dashboard

Link para acessar o dasboard: https://zomato-main.streamlit.app/

Este projeto apresenta um dashboard interativo para análise de dados da plataforma Zomato, abrangendo informações de restaurantes em diversos países, cidades e tipos de culinária. O objetivo é facilitar a visualização de métricas de negócio e ajudar na descoberta dos melhores lugares para comer ao redor do mundo.



## Objetivos do Projeto
- Centralizar dados de restaurantes globais em uma única interface.
- Responder perguntas de negócio sobre densidade gastronômica, avaliações médias e custos.
- Oferecer uma experiência de usuário (UX) fluida com filtros persistentes entre diferentes visões.

## Tecnologias e Setup
- **Linguagem:** Python 3
- **Interface:** Streamlit
- **Visualização de Dados:** Plotly e Folium
- **Manipulação de Dados:** Pandas e Numpy
- **Ambiente de Desenvolvimento:** JupyterLab

## Estrutura do Repositório
- `Home.py`: Página principal com métricas gerais e mapa de calor dos restaurantes.
- `pages/`: Contém as visões detalhadas por Países, Cidades e Restaurantes.
- `utils/`: Módulo `data_process.py` com as funções de limpeza e processamento de dados (Wrangling).
- `data/`: Dataset original em formato CSV.

## Funcionalidades Principais
- **Filtros Globais:** Seleção de países persistente entre todas as páginas do dashboard via `st.session_state`.
- **Cache de Dados:** Carregamento otimizado com `@st.cache_data` para máxima performance.
- **Geolocalização:** Mapa interativo com clusters de marcadores e popups informativos detalhados.
- **Métricas Customizadas:** Cálculo de densidade gastronômica e variabilidade de culinárias.
