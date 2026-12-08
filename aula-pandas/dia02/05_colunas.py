# %%

import pandas as pd

df = pd.read_csv("../data/transacoes.csv", sep=";")
df
# %%
df.info(memory_usage="deep")
# %%
df.shape
# %%
df.dtypes
# %%
# df = df.rename(columns={"QtdePontos": "qtPontos", "DescSistemaOrigem": "SistemaOrigem"})
# %%
renamed_columns = {"QtdePontos": "qtPontos", "DescSistemaOrigem": "SistemaOrigem"}
df.rename(columns=renamed_columns, inplace=True)
# %%

df[["IdCliente", "qtPontos"]]
# %%
colunas = ["IdCliente", "qtPontos"]
df[colunas]
# %%
df[colunas].sample(5)
# %%
colunas = list(df.columns)
colunas.sort()
colunas

df = df[colunas]
# %%
df
# %%
