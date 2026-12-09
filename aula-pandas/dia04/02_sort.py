# %%

import pandas as pd

clientes = pd.read_csv("../data/clientes.csv", sep=";")

clientes["qtdePontos"].sort_values()

# %%
max_ponto = clientes["qtdePontos"].max()
filtro = clientes["qtdePontos"] == max_ponto
clientes[filtro]
# %%
clientes.sort_values(by="qtdePontos", ascending=False).head()
# %%

top_5 = (clientes.sort_values(by="qtdePontos", ascending=False)).head()["idCliente"]
top_5
# %%

brinquedo = pd.DataFrame(
    {
        "nome": ["kaue", "samuel", "gabriel"],
        "idade": [20, 19, 19],
        "salario": [2400, 3000, 2400]
    }
)

brinquedo.sort_values(by=["salario", "idade"], ascending=[False, True])
# %%
