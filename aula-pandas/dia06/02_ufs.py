# %%

import pandas as pd
import requests
from io import StringIO

url = "https://pt.wikipedia.org/wiki/Unidades_federativas_do_Brasil"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

dfs = pd.read_html(StringIO(response.text))
# %%

uf = dfs[1]
uf
# %%
def str_to_float(x):
    return float(x.replace(' ', '')
                 .replace(',', '.')
                 .replace('\xa0', ''))
# %%

colunas = ['Área (km²)', 'População (Censo 2022)']

uf['Área (km²)'] = uf['Área (km²)'].apply(str_to_float)

# %%
uf['População (Censo 2022)'] = uf['População (Censo 2022)'].apply(str_to_float)
uf
# %%
uf['População (Censo 2022)'].dtype
# %%
uf['PIB (2015)'] = uf['PIB (2015)'].apply(str_to_float)

# %%
uf['PIB per capita (R$) (2015)'] = uf['PIB per capita (R$) (2015)'].apply(str_to_float)
# %%

def mortalidade_int(x):
    return float(x.replace('‰', '')
                .replace(',', '.'))
uf['Mortalidade infantil (2016)'] = uf['Mortalidade infantil (2016)'].apply(mortalidade_int)

def classifica_bom(linha):
    return (linha["PIB per capita (R$) (2015)"] > 30_000 and
            linha['Mortalidade infantil (2016)'] < 15 and
            linha['IDH (2010)'] > 700)

# %%
filtro = uf.apply(classifica_bom, axis=1)
uf[filtro].sort_values(['PIB per capita (R$) (2015)', 'IDH (2010)'], ascending=False)
# %%
