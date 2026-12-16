# %%

import pandas as pd

# %%

dados = {
    "nome": ["Ana", "Carlos", None, "Maria", "Pedro", "Ana"],
    "idade": [20, 22, 25, None, 23, 20],
    "salario": [2500, 3000, 2800, 4000, None, 2500],
    "cidade": ["SP", "RJ", "SP", "MG", "RJ", "SP"]
}

df = pd.DataFrame(dados)
# %%

df.isnull().sum()
# %%
df
# %%
df.drop_duplicates(inplace=True)
# %%
media_idade = df["idade"].mean()
# %%
media_idade
# %%
df["idade"] = df["idade"].fillna(media_idade)
# %%
df["salario"] = df['salario'].fillna(df["salario"].median())
# %%
df.dropna(subset=["nome"], inplace=True)
# %%
df.isnull().sum().sum()
# %%
