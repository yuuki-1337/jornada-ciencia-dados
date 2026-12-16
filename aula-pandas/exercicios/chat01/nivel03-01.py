# %%

import pandas as pd

# %%

clientes = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "nome": ["Ana", "Carlos", "Maria", "João"],
    "cidade": ["SP", "RJ", "MG", "SP"]
})

vendas = pd.DataFrame({
    "id_cliente": [1, 2, 1, 3, 4, 2],
    "produto": ["Notebook", "Mouse", "Monitor",
                "Teclado", "Notebook", "Mouse"],
    "valor": [3500, 80, 1200, 150, 3500, 80]
})

# %%
clientes

# %%

vendas

# %%

cliente_venda = clientes.merge(vendas,how="left", left_on="id", right_on="id_cliente")
# %%

cliente_venda

# %%
cliente_venda.groupby("id")["valor"].sum()
# %%
cliente_venda.groupby("id")["valor"].sum().idxmax()

# %%
prod_mais_vendido = vendas['produto'].value_counts().idxmax()
prod_mais_vendido
# %%
fat_total_cidade = cliente_venda.groupby("cidade")["valor"].sum()
fat_total_cidade
# %%
