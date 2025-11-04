# etl_filmes.py
# ETL de Dados de Filmes – Etapa de Transformação

import pandas as pd

# ====== ETAPA 1: EXTRAÇÃO ======
caminho_dados = "../data/filmes_raw.csv"
df = pd.read_csv(caminho_dados)

print("✅ Dados brutos carregados com sucesso!")
print(df.head(), "\n")

# ====== ETAPA 2: TRANSFORMAÇÃO ======

# 1️⃣ Remover linhas sem título
df = df.dropna(subset=["titulo"])

# 2️⃣ Preencher durações faltantes com a média
media_duracao = df["duracao_min"].mean()
df["duracao_min"] = df["duracao_min"].fillna(media_duracao)

# 3️⃣ Padronizar os títulos (capitalização)
df["titulo"] = df["titulo"].str.strip().str.title()

# 4️⃣ Padronizar gêneros (primeira letra maiúscula)
df["genero"] = df["genero"].str.strip().str.title()

# 5️⃣ Calcular a idade do filme
df["idade_filme"] = 2025 - df["ano_lancamento"]

# 6️⃣ Ordenar por ano de lançamento
df = df.sort_values(by="ano_lancamento")

print("✅ Dados transformados:")
print(df.head(), "\n")

# ====== ETAPA 3: CARREGAMENTO ======
# (salvar o dataset limpo)
caminho_saida = "../data/filmes_clean.csv"
df.to_csv('../data/filmes_clean.csv', index=False, sep=';', encoding='utf-8-sig')



print(f"💾 Arquivo limpo salvo em: {caminho_saida}")
