"""F3, passo 7: regra de atribuição do endereço ao setor (Artigo 2 × Artigo 3).

Regra do Artigo 2 (passo 2): vale o código de setor do CNEFE quando ele existe na malha de 2022; quando não existe,
vale o setor que contém a coordenada. Regra do Artigo 3: todo endereço vai para o setor que contém a coordenada.

O passo faz três coisas:
  A. refaz ps.parquet e setor_N.parquet pela regra do Artigo 3 numa cópia da work (<work>_ponto). Todo o resto da
     work é copiado sem mudança. Endereços cuja coordenada cai fora dos setores da própria UF são procurados nas
     outras UFs; os que não caem em setor nenhum ficam fora;
  B. roda os passos 4 e 5 sobre a cópia (sensibilidade). As saídas principais não são tocadas;
  C. compara a fronteira direta sem piso do Artigo 2 (regra do passo 2) com a do Artigo 3
     (vizinhanca_por_projeto_setor.parquet) e dá a causa de cada divergência; compara os domicílios por projeto.

Uso:
  python3 -I f3_07_regra_endereco.py <BR_setores_CD2022.gpkg> <pasta_cnefe_UF_zip> <work> \
      <vizinhanca_por_projeto_setor.parquet> <recorte_por_assentamento.csv> <saida_sensibilidade> <saida_diagnostico> \
      <data_da_rodada AAAA-MM-DD>
A data é repassada ao passo 5 (campo "data" do resumo.json da sensibilidade); também pode vir de F3_DATA_RODADA.

Saídas em <saida_diagnostico>: fronteira_divergencias_projeto.csv, fronteira_divergencias_setor.csv,
domicilios_por_regra.csv, enderecos_sem_setor.csv, regra_endereco_resumo.json.
"""
import sys, os, glob, json, shutil, subprocess, zipfile
import numpy as np, pandas as pd, geopandas as gpd

gpkg, cdir, work, viz_p, rec_p, sai_s, sai_d = sys.argv[1:8]
DATA = sys.argv[8] if len(sys.argv) > 8 else os.environ.get('F3_DATA_RODADA', '')
if not DATA: sys.exit('informe a data da rodada (AAAA-MM-DD) como 8º argumento ou em F3_DATA_RODADA')
aqui = os.path.dirname(os.path.abspath(__file__))
wp = work.rstrip('/') + '_ponto'
os.makedirs(sai_s, exist_ok=True); os.makedirs(sai_d, exist_ok=True)

# ---------------------------------------------------------------- A. ps e setor_N pela coordenada
if os.path.exists(wp): shutil.rmtree(wp)
shutil.copytree(work, wp)
per = gpd.read_parquet(f'{work}/perimetros.parquet')
ufs = [os.path.basename(z)[:2] for z in sorted(glob.glob(f'{cdir}/*.zip'))]
sN, ps, pp, sobra, cand_todos = [], [], [], [], set()
cont = {'enderecos': 0, 'outra_uf': 0, 'sem_setor': 0}; sem_setor = None


def le_setores(uf):
    return gpd.read_file(gpkg, columns=['CD_SETOR'], where=f"CD_UF = '{uf}'", engine='pyogrio').to_crs(per.crs)


def acumula(g, st, cand):
    """g: pontos com coluna s (setor pela coordenada). Soma N(s), n(s, j) e endereços distintos em perímetro por setor."""
    sN.append(g.groupby('s').agg(N=('nv13', 'size'), N13=('nv13', 'sum')))
    c = g[g.s.isin(cand)]
    if len(c):
        h = gpd.sjoin(c, per[['cd_sipra', 'geometry']], predicate='within')
        ps.append(h.assign(nv_alto=h.NV_GEO_COORD > 3).groupby(['s', 'cd_sipra']).agg(n=('nv13', 'size'), n13=('nv13', 'sum'), n_nv_alto=('nv_alto', 'sum')))
        pp.append(h[~h.index.duplicated()].groupby('s').size())


for uf in ufs:
    st = le_setores(uf)
    cand = set(gpd.sjoin(st, per[['cd_sipra', 'geometry']], predicate='intersects').CD_SETOR); cand_todos |= cand
    zf = zipfile.ZipFile(glob.glob(f'{cdir}/{uf}_*.zip')[0])
    for ch in pd.read_csv(zf.open(zf.namelist()[0]), sep=';', usecols=['COD_SETOR', 'LATITUDE', 'LONGITUDE', 'NV_GEO_COORD', 'COD_ESPECIE'], dtype={'COD_SETOR': str}, chunksize=1_000_000):
        ch = ch[ch.COD_ESPECIE == 1]
        g = gpd.GeoDataFrame(ch[['NV_GEO_COORD']].assign(nv13=ch.NV_GEO_COORD <= 3, cod=ch.COD_SETOR.str[:15]),
                             geometry=gpd.points_from_xy(ch.LONGITUDE, ch.LATITUDE), crs=4674).to_crs(per.crs)
        h = gpd.sjoin(g, st, predicate='within', how='left'); h = h[~h.index.duplicated()]
        g['s'] = h.CD_SETOR.reindex(g.index).values
        cont['enderecos'] += len(g)
        if g.s.isna().any(): sobra.append(g[g.s.isna()].drop(columns='s'))
        acumula(g[g.s.notna()], st, cand)
    print(uf, cont, flush=True)

# coordenadas fora dos setores da própria UF
if sobra:
    r = pd.concat(sobra); r = gpd.GeoDataFrame(r.reset_index(drop=True), geometry='geometry', crs=per.crs)
    for uf in ufs:
        if not len(r): break
        st = le_setores(uf)
        h = gpd.sjoin(r, st, predicate='within'); h = h[~h.index.duplicated()]
        if len(h):
            cand = set(gpd.sjoin(st[st.CD_SETOR.isin(h.CD_SETOR)], per[['cd_sipra', 'geometry']], predicate='intersects').CD_SETOR)
            g = r.loc[h.index].copy(); g['s'] = h.CD_SETOR
            acumula(g, st, cand); cont['outra_uf'] += len(g); r = r.drop(index=h.index)
    cont['sem_setor'] = len(r)
    sem_setor = r
print('sobras:', cont, flush=True)

sN = pd.concat(sN).groupby(level=0).sum().reset_index().rename(columns={'s': 'setor'})
ps = pd.concat(ps).groupby(level=[0, 1]).sum().reset_index().rename(columns={'s': 'setor'})
perim_ponto = pd.concat(pp).groupby(level=0).sum()
sN.to_parquet(f'{wp}/setor_N.parquet', index=False); ps.to_parquet(f'{wp}/ps.parquet', index=False)
perim_ponto.rename('n').rename_axis('setor').reset_index().to_parquet(f'{wp}/enderecos_em_perimetro_por_setor.parquet', index=False)

# ---------------------------------------------------------------- B. passos 4 e 5 na cópia
for cmd in [['f3_04_projeto_entorno.py', wp], ['f3_05_testes.py', wp, sai_s, DATA]]:
    subprocess.run([sys.executable, '-I', f'{aqui}/{cmd[0]}'] + cmd[1:], check=True)

# ---------------------------------------------------------------- C. diagnóstico
rel = pd.read_parquet(f'{work}/relacao.parquet')
U5 = set(rel.cd_sipra[rel.univ_v05]); rel = rel.set_index('cd_sipra')
st = pd.read_parquet(f'{work}/setores.parquet').drop_duplicates('CD_SETOR').rename(columns={'CD_SETOR': 'setor'})
st['sit'] = st.CD_SIT.fillna('0').astype(int); st['tip'] = st.CD_TIPO.fillna('0').astype(int)
fr = pd.read_parquet(f'{work}/fronteira.parquet').rename(columns={'CD_SETOR': 'setor'})
frs = set(map(tuple, fr[['cd_sipra', 'setor']].values))
psA = pd.read_parquet(f'{work}/ps.parquet'); psP = ps
NP = sN.set_index('setor').N


def eleg(p, N):
    n = p[p.n > 0].groupby('setor').n.sum()
    e = st.sit.isin([5, 6, 7, 8]) & st.tip.eq(0) & st.setor.map(n).fillna(0).eq(0) & st.setor.map(N).fillna(0).gt(0)  # 23/11: dom_setor > 0
    return set(st.setor[e]), n


NA = pd.read_parquet(f'{work}/setor_N.parquet').set_index('setor').N
elA, nA = eleg(psA, NA); elP, _ = eleg(psP, NP)
fA = fr[fr.setor.isin(elA)]; fP = fr[fr.setor.isin(elP)]
M = set(fA.cd_sipra) & U5; MP = set(fP.cd_sipra) & U5

d = pd.read_parquet(viz_p); d['tv'] = d.tipo_vizinhanca.astype(str)
dfr = d[d.tv == 'fronteira']
pe = dfr[dfr.situacao_setor.isin(list('5678')) & dfr.tipo_setor.eq('0') & dfr.dom_em_perimetro.eq(0)]
P = set(pe.cd_sipra)

per5880 = per.to_crs(5880)
dg = {}


def geo(setores):
    falta = [s for s in setores if s not in dg]
    if falta:
        g = gpd.read_file(gpkg, columns=['CD_SETOR'], where='CD_SETOR IN (%s)' % ','.join(f"'{x}'" for x in falta), engine='pyogrio').to_crs(5880)
        for k, v in g.dissolve('CD_SETOR').geometry.items(): dg[k] = v


def br(x, nd=1):
    return f'{x:.{nd}f}'.replace('.', ',')


def causa(c, s, grupo, q, pp_s, nA_s):
    tv = set(q.tv)
    if grupo == 'so_A2':
        if pp_s > 0:
            em = int(q.dom_em_perimetro.max()) if len(q) else 'setor fora da tabela'
            return 'atribuicao_endereco', f'pela coordenada, {pp_s} endereço(s) em perímetro caem no setor (A3: dom_em_perimetro {em}); pelo código do CNEFE, 0 (A2)'
        if NP.get(s, 0) == 0 and not len(q):
            return 'atribuicao_endereco', 'pela coordenada o setor não tem domicílio, e o A3 não o lista; pelo código do CNEFE tem, e nenhum em perímetro (A2)'
        geo([s]); p = per5880[per5880.cd_sipra == c].union_all(); dist = dg[s].distance(p)
        if len(q) and 'fronteira' not in tv:
            return 'faixa_100m', f'setor a {br(dist)} m do perímetro (EPSG 5880): na faixa do A2; o A3 o põe só nos anéis'
        area = dg[s].intersection(p).area / 1e4
        onde = f'cruza o perímetro ({br(area, 2)} ha)' if area > 0 else f'fica a {br(dist)} m do perímetro'
        return 'outra', (f'setor {onde}, sem endereço em perímetro nas duas regras e com {int(NP.get(s, 0))} domicílios pela coordenada, '
                         'mas não aparece em nenhuma vizinhança do A3: a conferir com o Pedro (perímetro do A3?)')
    if (c, s) not in frs:
        geo([s]); p = per5880[per5880.cd_sipra == c].union_all()
        return 'faixa_100m', f'setor a {br(dg[s].distance(p))} m do perímetro (EPSG 5880): fora da faixa do A2; o A3 o põe na fronteira'
    if nA_s > 0:
        return 'atribuicao_endereco', f'pelo código do CNEFE, {nA_s} endereço(s) em perímetro no setor (A2); pela coordenada, {pp_s} (A3)'
    return 'outra', 'a conferir'


stx = st.set_index('setor')
rows = []
for c in sorted((M - P) | (P - M)):
    grupo = 'so_A2' if c in M else 'so_A3'
    mine = set(fA.setor[fA.cd_sipra == c]); dp = d[d.cd_sipra == c]
    ped = set(pe.setor[pe.cd_sipra == c])
    for s in sorted(mine | ped):
        q = dp[dp.setor == s]; pp_s = int(perim_ponto.get(s, 0)); nA_s = int(nA.get(s, 0))
        ca, de = causa(c, s, grupo, q, pp_s, nA_s)
        rows.append(dict(cd_sipra=c, nome=rel.nome.get(c), municipio=rel.municipio.get(c), grupo={'so_A2': 'so_A2_3378', 'so_A3': 'so_A3_3350'}[grupo],
                         setor=s, causa=ca, detalhe=de, elegivel_A2=s in mine, elegivel_A3=s in ped, na_faixa_100m_A2=(c, s) in frs,
                         CD_SIT=stx.sit[s], CD_TIPO=stx.tip[s], tipos_vizinhanca_A3='|'.join(sorted(set(q.tv))) or 'ausente',
                         end_cnefe_em_perimetro_A2=nA_s, end_cnefe_em_perimetro_pela_coordenada=pp_s,
                         dom_em_perimetro_A3=q.dom_em_perimetro.max() if len(q) else np.nan,
                         dom_setor_A3=q.dom_setor.max() if len(q) else np.nan))
t = pd.DataFrame(rows)
t.to_csv(f'{sai_d}/fronteira_divergencias_setor.csv', index=False, lineterminator='\n')
proj = []
for c, g in t.groupby('cd_sipra', sort=True):
    proj.append(dict(cd_sipra=c, nome=g.nome.iloc[0], municipio=g.municipio.iloc[0], grupo=g.grupo.iloc[0],
                     causa='+'.join(sorted(set(g.causa))), n_setores_decisivos=len(g), setores_decisivos='|'.join(g.setor),
                     detalhe=' / '.join(dict.fromkeys(g.detalhe))))
proj = pd.DataFrame(proj)
proj.to_csv(f'{sai_d}/fronteira_divergencias_projeto.csv', index=False, lineterminator='\n')

# domicílios (endereços do CNEFE em perímetro) por projeto, nas duas regras, e os do Artigo 3
rec = pd.read_csv(rec_p, dtype={'cd_sipra': str}).set_index('cd_sipra')
u = sorted(U5)
dom = pd.DataFrame(index=pd.Index(u, name='cd_sipra'))
dom['enderecos_regra_A2'] = psA.groupby('cd_sipra').n.sum().reindex(u).fillna(0).astype(int)
dom['enderecos_regra_coordenada'] = psP.groupby('cd_sipra').n.sum().reindex(u).fillna(0).astype(int)
dom['domicilios_A3'] = rec.dom.reindex(u)
dom['diferenca_coordenada_menos_A2'] = dom.enderecos_regra_coordenada - dom.enderecos_regra_A2
dom.reset_index().to_csv(f'{sai_d}/domicilios_por_regra.csv', index=False, lineterminator='\n')

# endereços cuja coordenada não cai em setor nenhum: na regra do A2, os de código válido ficam no setor do código e
# contam no projeto se o código é de setor que cruza perímetro e o ponto está no perímetro (mesma conta do passo 2)
codigos = set(st.setor)
ss = sem_setor.copy() if cont['sem_setor'] else gpd.GeoDataFrame(columns=['cod', 'geometry'], geometry='geometry', crs=per.crs)
ss['codigo_na_malha'] = ss.cod.isin(codigos)
hp = gpd.sjoin(ss, per[['cd_sipra', 'geometry']], predicate='within', how='left')
hp['entra_na_regra_A2'] = hp.codigo_na_malha & hp.cod.isin(cand_todos) & hp.cd_sipra.notna()
pts = ss.to_crs(4674)
sem = pd.DataFrame({'cod_setor_cnefe': ss.cod.values, 'codigo_na_malha': ss.codigo_na_malha.values,
                    'longitude': pts.geometry.x.round(7).values, 'latitude': pts.geometry.y.round(7).values})
pj_ss = hp.groupby(level=0).cd_sipra.apply(lambda x: '|'.join(sorted(x.dropna())))
sem['projetos_que_contem_o_ponto'] = pj_ss.reindex(ss.index).fillna('').values
sem['entra_na_regra_A2'] = hp.groupby(level=0).entra_na_regra_A2.any().reindex(ss.index).values
sem = sem.sort_values(['cod_setor_cnefe', 'longitude', 'latitude']).reset_index(drop=True)
sem.to_csv(f'{sai_d}/enderecos_sem_setor.csv', index=False, lineterminator='\n')
afet = hp[hp.entra_na_regra_A2 & hp.cd_sipra.isin(U5)].cd_sipra.value_counts().sort_index()
sem_res = dict(total=len(sem), codigo_na_malha=int(sem.codigo_na_malha.sum()), codigo_fora_da_malha=int((~sem.codigo_na_malha).sum()),
               em_algum_perimetro=int(sem.projetos_que_contem_o_ponto.ne('').sum()), entram_na_regra_A2=int(sem.entra_na_regra_A2.sum()),
               projetos_do_universo_afetados={k: int(v) for k, v in afet.items()})

bP = pd.read_parquet(f'{wp}/base_projeto.parquet'); bA = pd.read_parquet(f'{work}/base_projeto.parquet')
com_piso = lambda b: int(b[b.cd_sipra.isin(U5)].E_fronteira__agua_cen.notna().sum())
dd = dom.diferenca_coordenada_menos_A2
res = dict(
    enderecos=cont,
    fronteira_sem_piso=dict(regra_A2=len(M), regra_coordenada=len(MP), A3=len(P), coordenada_e_A3=len(MP & P),
                            so_coordenada=sorted(MP - P), so_A3=sorted(P - MP)),
    fronteira_com_piso_30=dict(regra_A2=com_piso(bA), regra_coordenada=com_piso(bP)),
    enderecos_sem_setor=sem_res,
    divergencias_regra_A2=proj.groupby(['grupo', 'causa']).size().rename('n').reset_index().to_dict('records'),
    domicilios=dict(projetos=len(dom), mudam=int(dd.ne(0).sum()), sobem=int(dd.gt(0).sum()), descem=int(dd.lt(0).sum()),
                    soma_diferenca=int(dd.sum()), mediana_abs_dos_que_mudam=float(dd[dd.ne(0)].abs().median()) if dd.ne(0).any() else 0.0,
                    iguais_A3_regra_A2=int(dom.enderecos_regra_A2.eq(dom.domicilios_A3).sum()),
                    iguais_A3_regra_coordenada=int(dom.enderecos_regra_coordenada.eq(dom.domicilios_A3).sum())))
json.dump(res, open(f'{sai_d}/regra_endereco_resumo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k != 'divergencias_regra_A2'}, ensure_ascii=False)[:3000])
