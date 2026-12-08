# %%

import pandas as pd

df = pd.read_csv("../data/transacoes.csv", sep=";")
df.head()
# %%

pontos = [10, 1, 1, 1, 50, 100, 130, 1, 1, 30, 25, 50]

valores_50_mais = []
filtro = []
for i in pontos:
    filtro.append(i>=50)

resultado = []
for i in range(len(pontos)):
    if filtro[i]:
        resultado.append(pontos[i])

resultado


# %%

brinquedo = pd.DataFrame(
    {
        "nome": ["teo", "kaue", "jullia"],
        "idade": [32,35,14],
        "uf": ["sp", "pr", "rj"]
    }
)

filtro = brinquedo["idade"] >= 18
# %%

brinquedo[filtro]

# %%
pontos = df["QtdePontos"]
filtro_pontos = (pontos >= 50) | (pontos <= 100)

# %%
df[filtro_pontos]
# %%
