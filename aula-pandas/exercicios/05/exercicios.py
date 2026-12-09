# %%

import pandas as pd

transacoes = pd.read_csv("../../data/transacoes.csv", sep=";")

transacoes
# %%
# Para verificar a primeira transação de cada usuario
transacoes = transacoes.sort_values("DtCriacao")
# %%
transacoes["Data"] = pd.to_datetime(transacoes["DtCriacao"]).dt.date
# %%
transacoes.drop_duplicates(keep="first", subset=['IdCliente', 'Data'])
# %%

first = (transacoes.sort_values('DtCriacao').drop_duplicates(keep='first', subset=['IdCliente', 'Data']))

last = (transacoes.sort_values('DtCriacao').drop_duplicates(keep='last', subset=['IdCliente', 'Data']))

pd.concat([last, first])
# %%
