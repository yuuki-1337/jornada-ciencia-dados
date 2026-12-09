# %%

import pandas as pd


# %%
df = pd.DataFrame(
    {
        "nome": ['teo', 'lara', 'nah', 'bia', 'nah', 'lara', 'nah', 'nah'],
        "sobrenome": ['calvo', 'calvo', 'ataide', 'ataide', 'silva', 'silva', 'silva', 'silva'],
        "salario": [2132, 1231, 454, 6543, 6532, 4322, 987, 2134],
    }
)
# %%
df
# %%
df.drop_duplicates(keep='last')
# %%
df = df.sort_values("salario", ascending=False)

df.drop_duplicates(keep='last', subset=['nome', 'sobrenome'])
# %%
