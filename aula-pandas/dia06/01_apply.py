# %%

import pandas as pd

df = pd.read_csv("../data/clientes.csv", sep=";")
df.head()
# %%

def get_last_id(x):
    return x.split('-')[-1]
# %%
get_last_id('000dc0f6-e4f2-4a42-b8cd-b586ed1c709a')
# %%
id_novo = [get_last_id(i) for i in df["idCliente"]]
id_novo
# %%
df["NovoId"] = id_novo
df.head()

# %%

df["idCliente"] = df['idCliente'].apply(get_last_id)

# %%
df.head()
# %%
