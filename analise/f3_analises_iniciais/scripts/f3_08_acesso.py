"""F3, passo 8: acesso (seção 6 do protocolo v0.5.3).

Carência de acesso: endereço de domicílio particular do CNEFE a mais de 5 km da via de tráfego permanente mais
próxima (sensibilidades: 2 e 10 km; distância contínua). Vias: SNV do DNIT e OpenStreetMap.

- SNV: todos os trechos, menos os planejados (PLA), as travessias (TRV) e os em obra de implantação (EOI).
- OpenStreetMap: vias com highway em motorway, trunk, primary, secondary, tertiary (e os _link), unclassified,
  residential e living_street. Sensibilidade "com track": acrescenta highway=track (estradas de terra sem
  classificação). O que conta como via permanente não está fixado no protocolo: escolha a conferir (README).
- Distância em EPSG 5880, do ponto do endereço à via mais próxima, em qualquer UF.

Projeto: p(j) = fração dos endereços do projeto (os mesmos do passo 2: dentro do perímetro) acima do limiar.
Entorno: mesma regra principal do passo 4, com os endereços no lugar dos domicílios do Censo: setores elegíveis
(rural 5 a 8, tipo 0, sem endereço em perímetro), por município e forma de ocupação (aglomerado ou disperso),
ponderado por a(j) e pela distribuição dos endereços do projeto entre municípios; abaixo de 30 endereços, a Região
Geográfica Imediata da mesma forma. D = (p − e) × 100; classe com margem m = 10; projeto com ao menos 10 endereços.

Uso: python3 -I f3_08_acesso.py <BR_setores_CD2022.gpkg> <pasta_cnefe_UF_zip> <work> <snv.parquet> <saida> \
        [<osm.pbf>[,<osm2.pbf>...]] [<data AAAA-MM-DD>]
O OSM pode vir em vários recortes (por região ou UF), separados por vírgula: uma via que cruza a divisa aparece em
mais de um recorte, o que não muda a distância à via mais próxima. Sem o OSM (ou com "-"), roda só com o SNV, como
teste técnico: o resultado não é o acesso do protocolo.
"""
import sys, os, glob, json, zipfile
import numpy as np, pandas as pd, geopandas as gpd, shapely

gpkg, cdir, work, snv_p, sai = sys.argv[1:6]
osm_p = sys.argv[6] if len(sys.argv) > 6 and sys.argv[6] != '-' else None
DATA = sys.argv[7] if len(sys.argv) > 7 else ''
os.makedirs(sai, exist_ok=True)
LIM = [2, 5, 10]
CLASSES_OSM = {'motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'motorway_link', 'trunk_link', 'primary_link',
               'secondary_link', 'tertiary_link', 'unclassified', 'residential', 'living_street'}

# ---------------------------------------------------------------- vias
snv = gpd.read_parquet(snv_p)
snv = snv[~snv.sg_legenda.isin(['PLA', 'TRV', 'EOI'])].to_crs(5880)
SNV = snv.geometry.values
fonte = 'SNV (teste técnico, sem OSM)'
OSM_DIR = None
if osm_p and os.path.isdir(osm_p):
    # vias do OSM já extraídas por recorte (osm_extrai_vias.py), lidas por UF: só as que caem na caixa da UF
    # ampliada em 50 km, a distância máxima medida; o resultado é o mesmo de carregar o país inteiro
    OSM_DIR = sorted(glob.glob(f'{osm_p}/*.parquet')); fonte = 'SNV e OpenStreetMap'
elif osm_p:
    cache = f'{work}/vias_osm.parquet'
    if not os.path.exists(cache):
        import osmium
        wkb = osmium.geom.WKBFactory()
        geo, cls, ids = [], [], []
        for arq in osm_p.split(','):
            fp = (osmium.FileProcessor(arq).with_locations(f'sparse_file_array,{work}/osm_nos.cache')
                  .with_filter(osmium.filter.KeyFilter('highway')))
            for o in fp:
                if o.is_way():
                    h = o.tags.get('highway')
                    if h in CLASSES_OSM or h == 'track':
                        try:
                            geo.append(wkb.create_linestring(o)); cls.append(h); ids.append(o.id)
                        except Exception:
                            pass
            if os.path.exists(f'{work}/osm_nos.cache'): os.remove(f'{work}/osm_nos.cache')
        g = gpd.GeoDataFrame({'way': ids, 'highway': cls}, geometry=gpd.GeoSeries.from_wkb(geo, crs=4326)).drop_duplicates('way')
        g.to_crs(5880).to_parquet(cache, index=False, write_covering_bbox=True)
    OSM_DIR = [cache]; fonte = 'SNV e OpenStreetMap'

n_vias = {}
def arvores(caixa):
    """Árvores de vias para a caixa (EPSG 5880) ampliada em 50 km."""
    global arv
    x0, y0, x1, y1 = caixa; bb = (x0 - 50_000, y0 - 50_000, x1 + 50_000, y1 + 50_000)
    v = {'principal': [SNV]}
    if OSM_DIR:
        v['com_track'] = [SNV]
        for f in OSM_DIR:
            o = gpd.read_parquet(f, columns=['way', 'highway', 'geometry'], bbox=bb)
            if not len(o): continue
            o = o[~o.way.isin(arvores.vistas)]; arvores.vistas.update(o.way)   # a mesma via em dois recortes conta uma vez
            pr = o.geometry.values[o.highway.isin(CLASSES_OSM).values]
            v['principal'].append(pr); v['com_track'].append(o.geometry.values)
        arvores.vistas.clear()
    arv = {k: shapely.STRtree(np.concatenate([np.asarray(a) for a in vv])) for k, vv in v.items()}
    for k in arv: n_vias[k] = max(n_vias.get(k, 0), len(arv[k]))
arvores.vistas = set()
print('fonte:', fonte, '| recortes OSM:', len(OSM_DIR or []), flush=True)

def dist_km(x, y, k):
    pts = shapely.points(x, y)
    idx, d = arv[k].query_nearest(pts, max_distance=50_000, return_distance=True, all_matches=False)
    out = np.full(len(pts), 50.0); out[idx[0]] = d / 1000
    return out

# ---------------------------------------------------------------- endereços do projeto e do entorno
per = gpd.read_parquet(f'{work}/perimetros.parquet')
st_all = pd.read_parquet(f'{work}/setores.parquet').drop_duplicates('CD_SETOR').rename(columns={'CD_SETOR': 'setor'})
st_all['sit'] = st_all.CD_SIT.fillna('0').astype(int); st_all['tip'] = st_all.CD_TIPO.fillna('0').astype(int)
ps = pd.read_parquet(f'{work}/ps.parquet')
dentro = set(ps.setor[ps.n > 0])
sN = pd.read_parquet(f'{work}/setor_N.parquet').set_index('setor').N
eleg = set(st_all.setor[st_all.sit.isin([5, 6, 7, 8]) & st_all.tip.eq(0) & ~st_all.setor.isin(dentro)])
if os.path.exists(f'{work}/setores_fora_do_entorno.parquet'):
    eleg -= set(pd.read_parquet(f'{work}/setores_fora_do_entorno.parquet').setor)
attr = st_all.set_index('setor')[['sit', 'CD_MUN', 'CD_RGI']]

proj, ent = [], []
for z in sorted(glob.glob(f'{cdir}/*.zip')):
    uf = os.path.basename(z)[:2]
    st = gpd.read_file(gpkg, columns=['CD_SETOR'], where=f"CD_UF = '{uf}'", engine='pyogrio').to_crs(per.crs)
    arvores(st.to_crs(5880).total_bounds)
    cod_uf = set(st.CD_SETOR)
    cand = set(gpd.sjoin(st, per[['cd_sipra', 'geometry']], predicate='intersects').CD_SETOR)
    zf = zipfile.ZipFile(z)
    for ch in pd.read_csv(zf.open(zf.namelist()[0]), sep=';', usecols=['COD_SETOR', 'LATITUDE', 'LONGITUDE', 'COD_ESPECIE'],
                          dtype={'COD_SETOR': str}, chunksize=1_000_000):
        ch = ch[ch.COD_ESPECIE == 1].copy()
        ch['s'] = ch.COD_SETOR.str[:15]
        fora = ~ch.s.isin(cod_uf)                     # mesma regra do passo 2: código, ou o setor que contém o ponto
        if fora.any():
            pts = gpd.GeoDataFrame(ch.loc[fora, []], geometry=gpd.points_from_xy(ch.LONGITUDE[fora], ch.LATITUDE[fora]), crs=4674).to_crs(per.crs)
            hit = gpd.sjoin(pts, st[['CD_SETOR', 'geometry']], predicate='within', how='left'); hit = hit[~hit.index.duplicated()]
            ch.loc[fora, 's'] = hit.CD_SETOR.reindex(ch.index[fora]).values
        ch = ch[ch.s.notna()]
        quer = ch.s.isin(cand) | ch.s.isin(eleg)
        if not quer.any():
            continue
        c = ch[quer]
        g = gpd.GeoDataFrame(c[['s']], geometry=gpd.points_from_xy(c.LONGITUDE, c.LATITUDE), crs=4674).to_crs(5880)
        x, y = g.geometry.x.values, g.geometry.y.values
        dd = {k: dist_km(x, y, k) for k in arv}
        g = pd.DataFrame({'s': g.s.values, **{f'd_{k}': v for k, v in dd.items()}}, index=c.index)
        # projeto: ponto dentro do perímetro (setor candidato), como no passo 2
        cp = c[c.s.isin(cand)]
        if len(cp):
            gp = gpd.GeoDataFrame(cp[['s']], geometry=gpd.points_from_xy(cp.LONGITUDE, cp.LATITUDE), crs=4674).to_crs(per.crs)
            h = gpd.sjoin(gp, per[['cd_sipra', 'geometry']], predicate='within')
            proj.append(h[['cd_sipra', 's']].join(g.drop(columns='s')))
        ce = g[g.s.isin(eleg)]
        if len(ce):
            ent.append(ce)
    print(uf, sum(len(p) for p in proj), sum(len(e) for e in ent), flush=True)

proj = pd.concat(proj); ent = pd.concat(ent)
proj = proj.join(attr, on='s'); ent = ent.join(attr, on='s')
proj['forma'] = np.where(proj.sit.eq(8), 'disperso', 'aglomerado'); ent['forma'] = np.where(ent.sit.eq(8), 'disperso', 'aglomerado')

# ---------------------------------------------------------------- indicadores
ind = {f'acesso_{L}km': ('principal', L) for L in LIM}
if 'com_track' in arv: ind['acesso_5km_com_track'] = ('com_track', 5)
for nome, (k, L) in ind.items():
    proj[nome] = (proj[f'd_{k}'] > L).astype(float); ent[nome] = (ent[f'd_{k}'] > L).astype(float)
proj['dist_km'] = proj['d_principal'].clip(upper=50); ent['dist_km'] = ent['d_principal'].clip(upper=50)
IND = list(ind) + ['dist_km']

pj = proj.groupby('cd_sipra')[IND].mean(); pj['n_end'] = proj.groupby('cd_sipra').size()
mun_f = ent.groupby(['CD_MUN', 'forma'])[IND].mean(); mun_n = ent.groupby(['CD_MUN', 'forma']).size()
rgi_f = ent.groupby(['CD_RGI', 'forma'])[IND].mean()
w = proj.groupby(['cd_sipra', 'forma', 'CD_MUN', 'CD_RGI']).size().rename('w').reset_index()
a = w.groupby(['cd_sipra', 'forma']).w.sum(); a = (a / a.groupby(level=0).transform('sum')).rename('a')
w['w'] = w.w / w.groupby(['cd_sipra', 'forma']).w.transform('sum')
x = w.join(mun_f, on=['CD_MUN', 'forma']).join(mun_n.rename('n_mun'), on=['CD_MUN', 'forma'])
fb = w.join(rgi_f, on=['CD_RGI', 'forma'])
small = x.n_mun.fillna(0) < 30
x.loc[small, IND] = fb.loc[small, IND].values
E = {}
for c in IND:
    ok = x[c].notna()
    num = (x[c] * x.w).where(ok).groupby([x.cd_sipra, x.forma]).sum(); den = x.w.where(ok).groupby([x.cd_sipra, x.forma]).sum()
    ef = (num / den).replace([np.inf, -np.inf], np.nan).dropna(); aa = a.reindex(ef.index)
    E[c] = (ef * aa).groupby(level=0).sum() / aa.groupby(level=0).sum()
E = pd.DataFrame(E)

b = pd.read_parquet(f'{work}/base_projeto.parquet').set_index('cd_sipra')
u = b.index[b.univ_principal & b.tem_perimetro & b.n_end.gt(0)]
dif = pd.read_csv(f'{sai}/diferencial_projeto.csv').set_index('cd_sipra') if os.path.exists(f'{sai}/diferencial_projeto.csv') else None
o = pd.DataFrame(index=u)
o['n_end_acesso'] = pj.n_end.reindex(u)
for c in IND:
    o[f'p_{c}'] = pj[c].reindex(u) * (1 if c == 'dist_km' else 100)
    o[f'E_{c}'] = E[c].reindex(u) * (1 if c == 'dist_km' else 100)
    D = o[f'p_{c}'] - o[f'E_{c}']
    o[f'D_{c}'] = D.where(o.n_end_acesso.ge(10))
    if c != 'dist_km':
        o[f'classe_{c}'] = pd.Series(np.select([D > 10, D < -10, D.notna()], ['pior', 'melhor', 'igual'], default=None), index=u).where(o.n_end_acesso.ge(10))
o['mun'] = b.mun_principal.reindex(u); o['regiao'] = b.regiao.reindex(u)
o.reset_index().rename(columns={'index': 'cd_sipra'}).to_csv(f'{sai}/acesso_projeto.csv', index=False, float_format='%.4f', lineterminator='\n')

rng = np.random.default_rng(20261123)
def boot(D, g, reps=2000):
    d = pd.DataFrame({'D': D, 'g': g}).dropna(); arr = list(d.groupby('g').D.apply(np.array).values); G = len(arr)
    if G == 0:
        return np.nan, np.nan, np.nan, 0
    meds = np.array([np.median(np.concatenate([arr[i] for i in rng.integers(0, G, G)])) for _ in range(reps)])
    return float(np.median(d.D)), float(np.percentile(meds, 2.5)), float(np.percentile(meds, 97.5)), len(d)
rows = []
for c in IND:
    for reg in ['Brasil', 'Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']:
        oo = o if reg == 'Brasil' else o[o.regiao == reg]
        med, lo, hi, n = boot(oo[f'D_{c}'], oo.mun, 2000 if reg == 'Brasil' else 500)
        r = {'indicador': c, 'regiao': reg, 'n': n, 'mediana_p': oo[f'p_{c}'][oo[f'D_{c}'].notna()].median(),
             'mediana_e': oo[f'E_{c}'][oo[f'D_{c}'].notna()].median(), 'mediana_D': med, 'ic95_lo': lo, 'ic95_hi': hi}
        if c != 'dist_km':
            vc = oo[f'classe_{c}'].value_counts(); r.update({k: int(vc.get(k, 0)) for k in ['pior', 'igual', 'melhor']})
        rows.append(r)
R = pd.DataFrame(rows); R.to_csv(f'{sai}/h2_acesso.csv', index=False, float_format='%.4f', lineterminator='\n')
res = {'data': DATA, 'fonte_das_vias': fonte, 'vias_maximo_por_UF': n_vias,
       'enderecos_projeto': int(len(proj)), 'enderecos_entorno': int(len(ent)),
       'acesso_5km': R[(R.indicador == 'acesso_5km') & (R.regiao == 'Brasil')].iloc[0].to_dict()}
if os.path.exists(f'{sai}/h2_principal.csv'):
    h = pd.read_csv(f'{sai}/h2_principal.csv').set_index('item').mediana_D
    ac = res['acesso_5km']['mediana_D']
    nuc = {'agua': h['agua'], 'esgoto': h['esgoto'], 'lixo': h['lixo'], 'acesso': ac}
    res['quadro2_com_acesso'] = {
        'continuidade_plena': bool(all(abs(v) <= 10 for v in nuc.values())),
        'desvantagem_geral': bool(all(v > 10 for v in nuc.values()) and abs(np.mean([nuc['agua'], nuc['acesso']]) - np.mean([nuc['esgoto'], nuc['lixo']])) < 5),
        'sustenta_H2': bool(nuc['agua'] > 10 and nuc['acesso'] > 10 and abs(nuc['esgoto']) <= 10 and abs(nuc['lixo']) <= 10)}
json.dump(res, open(f'{sai}/acesso_resumo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
print(R.round(2).to_string(index=False)); print(json.dumps(res, ensure_ascii=False, default=str)[:1500])
