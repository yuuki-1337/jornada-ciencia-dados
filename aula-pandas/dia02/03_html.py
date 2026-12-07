# %%

import pandas as pd
import requests
from io import StringIO

url = "https://pt.wikipedia.org/wiki/Lista_de_universidades_federais_do_Brasil"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

dfs = pd.read_html(StringIO(response.text))

dfs
# %%

df_uf = dfs[1]
df_uf.to_csv("ufs.csv", sep=";", index=False)

# %%
