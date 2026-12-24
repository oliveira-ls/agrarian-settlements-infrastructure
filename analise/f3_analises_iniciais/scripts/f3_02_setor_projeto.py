"""F3, passo 2: do setor ao projeto (seção 3) pelos endereços de domicílio particular do CNEFE 2022.
Uso: python3 -I f3_02_setor_projeto.py <BR_setores_CD2022.gpkg> <pasta_cnefe_UF_zip> <work_dir>
Saídas: setores.parquet (atributos + vizinhança), ps.parquet (n(s,j)), setor_N.parquet (N(s))
"""
import sys, os, glob, zipfile
import numpy as np, pandas as pd, geopandas as gpd
gpkg, cdir, out = sys.argv[1:4]
per = gpd.read_parquet(f'{out}/perimetros.parquet')
cols = ['CD_SETOR','CD_SIT','CD_TIPO','CD_UF','CD_MUN','CD_RGI','CD_REGIAO']
per_b = per.to_crs(5880); per_b['geometry'] = per_b.buffer(100)   # fronteira direta: perímetro alargado em 100 m
ps, sN, fr, sts = [], [], [], []
reat = {'realocados': 0, 'sem_setor': 0}
for z in sorted(glob.glob(f'{cdir}/*.zip')):          # tudo por UF, para caber na memória
    uf = os.path.basename(z)[:2]
    st = gpd.read_file(gpkg, columns=cols, where=f"CD_UF = '{uf}'", engine='pyogrio').to_crs(per.crs)
    cand = set(gpd.sjoin(st[['CD_SETOR','geometry']], per[['cd_sipra','geometry']], predicate='intersects').CD_SETOR)
    jb = gpd.sjoin(st[['CD_SETOR','geometry']].to_crs(5880), per_b[['cd_sipra','geometry']], predicate='intersects')
    fr.append(jb[['CD_SETOR','cd_sipra']].drop_duplicates())
    st['toca_perimetro'] = st.CD_SETOR.isin(set(jb.CD_SETOR))
    sts.append(pd.DataFrame(st.drop(columns='geometry')))
    cod_uf = set(st.CD_SETOR); st_geo = st[['CD_SETOR','geometry']]; del jb
    zf = zipfile.ZipFile(z); name = zf.namelist()[0]
    for ch in pd.read_csv(zf.open(name), sep=';', usecols=['COD_SETOR','LATITUDE','LONGITUDE','NV_GEO_COORD','COD_ESPECIE'],
                          dtype={'COD_SETOR':str}, chunksize=1_000_000):
        ch = ch[ch.COD_ESPECIE == 1].copy()                # só domicílio particular
        ch['s'] = ch.COD_SETOR.str[:15]
        # Parte dos endereços do CNEFE traz código de setor que não existe na malha de 2022 (7,9% no país).
        # Esses endereços vão para o setor da malha que contém o ponto; os que não caem em setor nenhum ficam fora.
        fora = ~ch.s.isin(cod_uf)
        if fora.any():
            pts = gpd.GeoDataFrame(ch.loc[fora, []], geometry=gpd.points_from_xy(ch.LONGITUDE[fora], ch.LATITUDE[fora]), crs=4674).to_crs(per.crs)
            hit = gpd.sjoin(pts, st_geo, predicate='within', how='left')
            hit = hit[~hit.index.duplicated()]
            ch.loc[fora, 's'] = hit.CD_SETOR.reindex(ch.index[fora]).values
            reat['realocados'] += int(hit.CD_SETOR.notna().sum()); reat['sem_setor'] += int(hit.CD_SETOR.isna().sum())
            ch = ch[ch.s.notna()]
        ch['nv13'] = ch.NV_GEO_COORD <= 3
        sN.append(ch.groupby('s').agg(N=('nv13','size'), N13=('nv13','sum')))
        c = ch[ch.s.isin(cand)]
        if len(c):
            g = gpd.GeoDataFrame(c[['s','nv13','NV_GEO_COORD']], geometry=gpd.points_from_xy(c.LONGITUDE, c.LATITUDE), crs=4674).to_crs(per.crs)
            h = gpd.sjoin(g, per[['cd_sipra','geometry']], predicate='within')
            ps.append(h.assign(nv_alto=h.NV_GEO_COORD > 3).groupby(['s','cd_sipra']).agg(n=('nv13','size'), n13=('nv13','sum'), n_nv_alto=('nv_alto','sum')))
    del st, st_geo
    print(uf, len(cand), reat, flush=True)
pd.concat(sts).to_parquet(f'{out}/setores.parquet', index=False)
pd.concat(fr).to_parquet(f'{out}/fronteira.parquet', index=False)
sN = pd.concat(sN).groupby(level=0).sum().reset_index().rename(columns={'s':'setor'})
ps = pd.concat(ps).groupby(level=[0,1]).sum().reset_index().rename(columns={'s':'setor'})
sN.to_parquet(f'{out}/setor_N.parquet', index=False); ps.to_parquet(f'{out}/ps.parquet', index=False)
print('endereços com setor fora da malha, realocados pelo ponto:', reat['realocados'], '| sem setor:', reat['sem_setor'])
print('pares setor-projeto:', len(ps), '| projetos com endereço:', ps.cd_sipra.nunique(), '| endereços dentro:', int(ps.n.sum()))
