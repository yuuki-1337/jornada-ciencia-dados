# %%

import pandas as pd

idades = [32, 38, 30, 30, 31, 35, 25, 29, 31, 37, 27, 23, 36, 33, 39]

nomes = ["Kauê", "Samuel", "Jullia", "Yago", "Isa", "Ismael", "Christian", "Natasha", "Jesus", "David", "Ronnie", "Tiago", "Gabriel", "Jonas", "Bahia"]

series_idades = pd.Series(idades)
series_nomes = pd.Series(nomes)


# %%

df = pd.DataFrame()
df["idades"] = series_idades
df["nomes"] = series_nomes


# %%

df["nomes"]

# %%

df.iloc[0]
# %%
df.iloc[1]["nomes"]
# %%

df.iloc[-1]["idades"]

# %%
