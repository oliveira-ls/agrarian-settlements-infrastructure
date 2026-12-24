"""F3, passo 11: I de Moran do diferencial, só como diagnóstico descritivo, fora dos testes (seção 8.4, v0.5.1).

Para cada item, D da regra principal (diferencial_projeto.csv). Vizinhança: os 5 projetos mais próximos pela distância
entre os centroides dos perímetros (EPSG 5880), pesos padronizados por linha; inferência por 999 permutações
(semente fixa). Repetição com um projeto por componente conexa (projetos que dividem setor ficam na mesma componente;
fica o de menor código), para tirar a dependência criada pela atribuição setor → projeto.

Uso: python3 -I f3_11_moran.py <work> <saida>
"""
import sys
import numpy as np, pandas as pd, geopandas as gpd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from libpysal.weights import KNN
from esda.moran import Moran

work, sai = sys.argv[1:3]
o = pd.read_csv(f'{sai}/diferencial_projeto.csv').set_index('cd_sipra')
per = gpd.read_parquet(f'{work}/perimetros.parquet').to_crs(5880).set_index('cd_sipra')
cen = per.geometry.centroid
b = pd.read_parquet(f'{work}/base_projeto.parquet').set_index('cd_sipra')
ps = pd.read_parquet(f'{work}/ps.parquet'); ps = ps[(ps.n > 0) & ps.cd_sipra.isin(b.index)]
pj = pd.Index(sorted(ps.cd_sipra.unique())); st = pd.Index(sorted(ps.setor.unique()))
g = coo_matrix((np.ones(len(ps)), (pj.get_indexer(ps.cd_sipra), len(pj) + st.get_indexer(ps.setor))), shape=(len(pj) + len(st),) * 2)
_, lab = connected_components(g, directed=False)
comp = pd.Series(lab[:len(pj)], index=pj)

rows = []
for it in ['agua', 'esgoto', 'lixo', 'banheiro']:
    d = o[f'D_{it}'].dropna()
    d = d[d.index.isin(cen.index)]
    for versao, idx in [('todos', d.index), ('um_por_componente', d.index.to_series().groupby(comp.reindex(d.index).values).min().values)]:
        x = d.loc[sorted(idx)]
        pts = np.column_stack([cen.loc[x.index].x.values, cen.loc[x.index].y.values])
        w = KNN.from_array(pts, k=5); w.transform = 'r'
        np.random.seed(20261123)
        m = Moran(x.values, w, permutations=999)
        rows.append({'item': it, 'versao': versao, 'n': len(x), 'I': m.I, 'E_I': m.EI, 'z_perm': m.z_sim, 'p_perm': m.p_sim})
r = pd.DataFrame(rows)
r.to_csv(f'{sai}/moran_diferencial.csv', index=False, float_format='%.4f', lineterminator='\n')
print(r.round(4).to_string(index=False))
