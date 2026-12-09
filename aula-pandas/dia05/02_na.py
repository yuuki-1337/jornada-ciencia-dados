# %%

import pandas as pd

clientes = pd.read_csv("../data/clientes.csv", sep=";")
clientes


# %%
clientes = clientes.dropna(how="any")
# %%
clientes
# %%

df = pd.DataFrame(
    {
        "nome": ["kaue", None, "Nah", "Marcio"],
        "idade": [None, None, 43, 52],
        "salario": [3245, 3244, None, 3454]
    }
)

df.dropna(how="all", subset=["idade"])
# %%
df
# %%
df['idade'] = df['idade'].fillna(0)
# %%
df['idade'].astype(int)
# %%
