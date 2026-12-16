# %%

import pandas as pd

# %%

dados = {
    "departamento": ["TI", "RH", "TI", "Vendas", "RH",
                     "Vendas", "TI", "Vendas"],
    "funcionario": ["Ana", "João", "Pedro", "Maria",
                    "Carlos", "Lucas", "Julia", "Paulo"],
    "salario": [5000, 3000, 4500, 3500, 3200, 4000, 6000, 3800]
}

df = pd.DataFrame(dados)
# %%
df.groupby("departamento")["salario"].mean()
# %%
df.groupby("departamento")["salario"].max()
# %%
df.groupby("departamento")["funcionario"].count()
# %%
dpt_maior_media = df.groupby("departamento")["salario"].mean().idxmax()
# %%
dpt_maior_media
# %%
diff_salario = df["salario"].max() - df["salario"].min()
diff_salario
# %%
df.groupby("departamento").agg({
    "salario": ['max', 'min', 'mean'],
    "funcionario": ['count']
})
# %%
