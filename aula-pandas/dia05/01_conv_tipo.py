# %%

import pandas as pd

df = pd.read_csv("../data/clientes.csv", sep=";")


# %%
df["qtdePontos"].astype(float).astype(str)
# %%
df.sample(10)
# %%

df["DtCriacao"] = df["DtCriacao"].replace({"2024-02-01 00:00:00.000": "2024-02-01 09:00:00.000"})

# %%
filtro = df["DtCriacao"].isin(["2024-02-01 09:00:00.000"])
df[filtro]
# %%

df["DtCriacao"] = pd.to_datetime(df["DtCriacao"])
# %%
df["DtCriacao"]
# %%
df["DtCriacao"].isin([None])
# %%
