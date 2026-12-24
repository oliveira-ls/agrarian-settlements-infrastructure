"""Confere a distância do f3_08 (vias lidas pela caixa da UF + 50 km) contra força bruta (todas as vias de todos os
recortes, um recorte por vez, sem caixa). Amostra de 1.500 endereços do CNEFE por UF.

Uso: python3 -I conferencia_acesso_forca_bruta.py <UFs, ex. 53,17,28,51,35> <snv.parquet> <pasta_vias> <pasta CNEFE por UF> <BR_setores_CD2022.gpkg>
Resultado de 24/11/2026: 7.500 de 7.500 distâncias idênticas, nas duas versões da malha."""
import sys, glob, zipfile, gc
import numpy as np, pandas as pd, geopandas as gpd, shapely
CLASSES_OSM = {'motorway','trunk','primary','secondary','tertiary','motorway_link','trunk_link','primary_link',
               'secondary_link','tertiary_link','unclassified','residential','living_street'}
snv = gpd.read_parquet(sys.argv[2])
snv = snv[~snv.sg_legenda.isin(['PLA','TRV','EOI'])].to_crs(5880); SNV = snv.geometry.values
FS = sorted(glob.glob(f'{sys.argv[3]}/*.parquet'))
ufs = sys.argv[1].split(',')
pts_all = []
for uf in ufs:
    z = glob.glob(f'{sys.argv[4]}/{uf}*.zip')[0]; zf = zipfile.ZipFile(z)
    d = pd.read_csv(zf.open(zf.namelist()[0]), sep=';', usecols=['LATITUDE','LONGITUDE','COD_ESPECIE'])
    d = d[d.COD_ESPECIE == 1].sample(1500, random_state=1)
    g = gpd.GeoSeries(gpd.points_from_xy(d.LONGITUDE, d.LATITUDE), crs=4674).to_crs(5880)
    st = gpd.read_file(sys.argv[5], columns=['CD_SETOR'], where=f"CD_UF = '{uf}'", engine='pyogrio')
    caixa = st.to_crs(5880).total_bounds
    pts_all.append((uf, g.values, caixa)); del d, st; gc.collect()

# método do f3_08 (mesmo código, copiado da função arvores)
def metodo_f308(caixa, pts):
    x0, y0, x1, y1 = caixa; bb = (x0-50_000, y0-50_000, x1+50_000, y1+50_000)
    v = {'principal': [SNV], 'com_track': [SNV]}; vistas = set()
    for f in FS:
        o = gpd.read_parquet(f, columns=['way','highway','geometry'], bbox=bb)
        if not len(o): continue
        o = o[~o.way.isin(vistas)]; vistas.update(o.way)
        v['principal'].append(o.geometry.values[o.highway.isin(CLASSES_OSM).values]); v['com_track'].append(o.geometry.values)
    out = {}
    for k, vv in v.items():
        t = shapely.STRtree(np.concatenate([np.asarray(a) for a in vv]))
        idx, d = t.query_nearest(pts, max_distance=50_000, return_distance=True, all_matches=False)
        r = np.full(len(pts), 50.0); r[idx[0]] = d/1000; out[k] = r
    return out
A = {uf: metodo_f308(caixa, p) for uf, p, caixa in pts_all}

# força bruta: cada recorte inteiro, distância mínima acumulada, sem limite
B = {uf: {'principal': np.full(len(p), np.inf), 'com_track': np.full(len(p), np.inf)} for uf, p, _ in pts_all}
def acumula(geoms, k):
    t = shapely.STRtree(geoms)
    for uf, p, _ in pts_all:
        idx, d = t.query_nearest(p, return_distance=True, all_matches=False)
        m = np.full(len(p), np.inf); m[idx[0]] = d/1000; B[uf][k] = np.minimum(B[uf][k], m)
acumula(SNV, 'principal'); acumula(SNV, 'com_track')
for f in FS:
    o = gpd.read_parquet(f, columns=['highway','geometry'])
    acumula(o.geometry.values[o.highway.isin(CLASSES_OSM).values], 'principal'); acumula(o.geometry.values, 'com_track')
    del o; gc.collect()
for uf, p, _ in pts_all:
    for k in ['principal','com_track']:
        a = A[uf][k]; b = np.minimum(B[uf][k], 50.0)
        print(uf, k, 'n', len(a), 'iguais', int(np.isclose(a, b, atol=1e-9).sum()), 'max dif km', float(np.abs(a-b).max()),
              '| >5km', int((a > 5).sum()), int((b > 5).sum()), '| mediana', round(float(np.median(a)), 3))
