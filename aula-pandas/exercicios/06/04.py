# %%

# Exercicio referente ao dia 08

import pandas as pd


# %%

transacoes = pd.read_csv("../../data/transacoes.csv", sep=";")
transacoes.head()
# %%

transacao_produto = pd.read_csv("../../data/transacao_produto.csv", sep=";")
transacao_produto.head()
# %%

produtos = pd.read_csv("../../data/produtos.csv", sep=";")
produtos.head()
# %%

def to_capitalize(x: pd.DataFrame):
    x_columns = x.columns.to_list()
    x_columns = [i[:1].upper() + i[1:] for i in x_columns]
    x.columns = x_columns

# %%
to_capitalize(transacao_produto)
# %%

cliente_transacao_produto = transacoes.merge(transacao_produto, on="IdTransacao", how="left", )
cliente_transacao_produto[['IdTransacao', 'IdCliente', 'IdProduto']]

# %%
df_full = cliente_transacao_produto.merge(produtos, on=['IdProduto'])
df_full.head()
# %%
df_full = df_full[df_full["DescNomeProduto"]=="Presença Streak"]
df_full

# %%
df_full.groupby(by=["IdCliente"])["IdTransacao"].count().sort_values(ascending=False)
# %%

produtos = produtos[produtos['DescNomeProduto']=="Presença Streak"]
produtos

# %%
(transacoes.merge(transacao_produto, on="IdTransacao", how="left", )
            .merge(produtos, on=['IdProduto'], how='right')
            .groupby(by="IdCliente")["IdTransacao"]
            .count()
            .sort_values(ascending=False)
            .head(1)
)
# %%
