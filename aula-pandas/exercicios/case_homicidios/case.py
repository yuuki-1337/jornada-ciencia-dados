# %%

import pandas as pd
import os

# %%

def read_file(file_name: str):
    df = pd.read_csv(f"../../data/ipea/{file_name}.csv", sep=";")
    df = df.rename(columns={"valor": file_name})
    df = df.drop(["cod"], axis=1)
    df = df.set_index(["nome", "período"])
    return df

# %%
file_names = os.listdir("../../data/ipea/")

dfs = [read_file(i.split(".")[0]) for i in file_names]
# %%

dfs[-5]

# %%

df_full = pd.concat(dfs, axis=1).reset_index().sort_values(["período", "nome"])
df_full.head()
# %%
df_full.to_csv("homicidios_consolidado.csv", index=False, sep=';')
# %%
