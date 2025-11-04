ETL de Dados de Filmes

Projeto desenvolvido para praticar os conceitos fundamentais de Engenharia de Dados, implementando um pipeline ETL (Extract, Transform, Load) simples em Python.

Objetivo

Extrair, limpar e padronizar uma base de dados bruta de filmes, produzindo um conjunto final pronto para análises.

Etapas do processo ETL

Extração (Extract)
Leitura de um arquivo CSV com dados brutos contendo informações de filmes, como:

Título

Ano de lançamento

Gênero

Avaliação

Duração em minutos

Transformação (Transform)
Aplicação de diversas transformações nos dados:

Remoção de linhas sem título

Preenchimento de valores ausentes na duração com a média

Padronização de capitalização de textos

Cálculo da idade do filme

Ordenação por ano de lançamento

Carga (Load)
Gravação do dataset limpo em um novo arquivo CSV (filmes_clean.csv).

Tecnologias utilizadas

Python 3

Pandas

Estrutura do projeto

etl_filmes/
├── data/
│ ├── filmes_raw.csv
│ └── filmes_clean.csv
├── src/
│ └── etl_filmes.py
└── README.md

Como executar o projeto

Clonar este repositório:
git clone https://github.com/HenriqueSantos19/etl_filmes.git

Instalar as dependências:
pip install pandas

Executar o pipeline:
python src/etl_filmes.py

Conceitos aplicados

Extração, transformação e carga (ETL)

Limpeza e padronização de dados

Estruturação de projetos de dados em Python

Criação de portfólio para Engenharia de Dados

Autor

Projeto criado por João Henrique Santos, aspirante a Engenheiro de Dados 