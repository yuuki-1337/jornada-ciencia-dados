# %% 

import pandas as pd

transacoes = pd.read_csv("../data/transacoes.csv", sep=";")
transacoes.head()

# %%

clientes = pd.read_csv("../data/clientes.csv", sep=";")
clientes.rename(columns={'idCliente': 'IdCliente'}, inplace=True)
clientes.head()
# %%

transacoes.merge(right=clientes, how='left', left_on=["IdCliente"], right_on=["idCliente"],suffixes=['Transacao', 'Cliente']).head()
# %%
def to_capitalize(x: pd.DataFrame):
    x_columns = x.columns.to_list()
    x_columns = [i[:1].upper() + i[1:] for i in x_columns]
    x.columns = x_columns

def to_lower(x: pd.DataFrame):
    x_columns = x.columns.to_list()
    x_columns = [i[:1].lower() + i[1:] for i in x_columns]
    x.columns = x_columns

to_lower(clientes)
clientes

to_capitalize(transacoes)
# %%
clientes.head()

# %%
transacoes.head()

# %%
