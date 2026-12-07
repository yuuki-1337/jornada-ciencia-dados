# %%

import pandas as pd

idades = [32, 38, 30, 30, 31, 35, 25, 29, 31, 37, 27, 23, 36, 33, 39]

series_idades = pd.Series(idades)
series_idades

indexes = ["Kauê", "Samuel", "Jullia", "Yago", "Isa", "Ismael", "Christian", "Natasha", "Jesus", "David", "Ronnie", "Tiago", "Gabriel", "Jonas", "Bahia"]

series_idades = pd.Series(idades, index=indexes)
series_idades

series_idades["Jullia"]

# %%

series_idades.iloc[0]

# %%
series_idades.loc["Kauê"]
# %%
