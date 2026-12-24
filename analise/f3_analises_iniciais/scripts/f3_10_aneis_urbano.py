"""F3, passo 10: insumos de duas sensibilidades de entorno da seção 4 (rodada de 23/11/2026).

1. Anéis de 2, 5 e 10 km: pares setor × projeto dos setores rurais (CD_SIT 5 a 8, CD_TIPO 0) a até d km do perímetro
   (distância entre polígonos, EPSG 5880, perímetro original, sem simplificar). O passo 4 aplica as demais regras mínimas
   (sem endereço em perímetro, domicílio do CNEFE, piso de 30 domicílios com dado), como na fronteira direta.
2. Proximidade urbana: setores rurais de tipo 0 a até 5 km de algum setor urbano (CD_SIT 1 a 3) da malha, em
   qualquer UF. Saem de todas as versões de entorno na sensibilidade "sem setores a menos de 5 km de área urbana".

Saídas na work: aneis_2km.parquet, aneis_5km.parquet, aneis_10km.parquet (colunas CD_SETOR, cd_sipra) e
setores_urbanos_5km.parquet (coluna setor).
Uso: python3 -I f3_10_aneis_urbano.py <BR_setores_CD2022.gpkg> <work>
"""
import sys
import pandas as pd, geopandas as gpd

gpkg, work = sys.argv[1:3]
per = gpd.read_parquet(f'{work}/perimetros.parquet').to_crs(5880)
cols = ['CD_SETOR', 'CD_SIT', 'CD_TIPO', 'CD_UF']
rur, urb = [], []
for uf in sorted(pd.read_parquet(f'{work}/setores.parquet', columns=['CD_UF']).CD_UF.dropna().unique()):
    st = gpd.read_file(gpkg, columns=cols, where=f"CD_UF = '{uf}'", engine='pyogrio').to_crs(5880)
    sit = pd.to_numeric(st.CD_SIT, errors='coerce'); tip = pd.to_numeric(st.CD_TIPO, errors='coerce')
    rur.append(st[sit.isin([5, 6, 7, 8]) & tip.eq(0)][['CD_SETOR', 'geometry']])
    urb.append(st[sit.isin([1, 2, 3])][['CD_SETOR', 'geometry']])
    print(uf, len(rur[-1]), len(urb[-1]), flush=True)
rur = gpd.GeoDataFrame(pd.concat(rur, ignore_index=True), crs=5880)
urb = gpd.GeoDataFrame(pd.concat(urb, ignore_index=True), crs=5880)
print('rurais tipo 0 (feições):', len(rur), '| urbanos (feições):', len(urb), flush=True)

for d in [2, 5, 10]:
    j = gpd.sjoin(rur, per[['cd_sipra', 'geometry']], predicate='dwithin', distance=d * 1000)[['CD_SETOR', 'cd_sipra']].drop_duplicates()
    j.reset_index(drop=True).to_parquet(f'{work}/aneis_{d}km.parquet', index=False)
    print(f'anel {d} km: pares', len(j), '| projetos', j.cd_sipra.nunique(), flush=True)

# setor rural a até 5 km (distância entre polígonos) de algum setor urbano
perto = set(gpd.sjoin(rur, urb[['geometry']], predicate='dwithin', distance=5000).CD_SETOR)
pd.DataFrame({'setor': sorted(perto)}).to_parquet(f'{work}/setores_urbanos_5km.parquet', index=False)
print('setores rurais de tipo 0 a até 5 km de área urbana:', len(perto), 'de', rur.CD_SETOR.nunique())
