# %%

import pandas as pd

dados = {
    "produto": ["Notebook", "Mouse", "Teclado", "Monitor", "Mouse",
                "Notebook", "Teclado", "Monitor"],
    "preco": [3500, 80, 150, 1200, 80, 3500, 150, 1200],
    "quantidade": [2, 10, 5, 3, 8, 1, 7, 2],
    "categoria": ["Eletrônico", "Acessório", "Acessório",
                  "Eletrônico", "Acessório", "Eletrônico",
                  "Acessório", "Eletrônico"]
}

df = pd.DataFrame(dados)
# %%
df.head()
df.shape

# %%

df["faturamento"] = df["preco"] * df["quantidade"]
# %%
df.sort_values(["faturamento"], ascending=False).head(1)
# %%
df["faturamento"].mean()
# %%
df["faturamento"].sum()
# %%
sales = df[["quantidade", "categoria"]]
# %%
sales.head()
# %%
sales.groupby(by="categoria").count()
# %%
df.loc[df["faturamento"].idxmax()]
# %%
