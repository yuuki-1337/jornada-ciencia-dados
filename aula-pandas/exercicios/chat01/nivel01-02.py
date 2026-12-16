# %%

import pandas as pd
import numpy as np

# %%


dados = {
    "nome": ["Ana", "Carlos", "João", "Maria", "Pedro", "Lucas"],
    "idade": [20, 22, 19, 21, 23, 20],
    "nota": [8.5, 6.0, 9.0, 7.5, 5.0, 8.0],
    "curso": ["Python", "Java", "Python", "Java", "Python", "Java"]
}

df = pd.DataFrame(dados)
# %%
df.head()
# %%
df["nota"].mean()
# %%
df.loc[df["nota"].idxmax()]
# %%
filtro = df["nota"] >= 7
df[filtro]
# %%
df.groupby("curso")["nota"].mean()
# %%
df.sort_values(by="nota", ascending=False)

# %%

df["situacao"] = np.where(df["nota"] >= 7, "Aprovado", "Reprovado")
# %%
def aprova_aluno(nota):
    if nota >= 7:
        return "Aprovado"
    return "Reprovado"

df["situacao"] = df["nota"].apply(aprova_aluno)
# %%
