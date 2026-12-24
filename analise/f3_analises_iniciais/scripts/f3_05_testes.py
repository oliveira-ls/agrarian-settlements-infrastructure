"""F3, passo 5: classificação (seção 7), H1 (8.2), H2 (8.3), Quadro 2 e perfis (seção 9), sensibilidades (seção 10),
tabelas descritivas (8.1 agrovilas, 8.5 fase por idade) e matriz de indicadores para o Artigo 3.
Uso: python3 -I f3_05_testes.py <work_dir> <saida_dir> <data_da_rodada AAAA-MM-DD>
A data vai para o campo "data" do resumo.json. Também pode vir da variável F3_DATA_RODADA. Não se usa o relógio,
para que a mesma rodada dê o mesmo resumo.json byte a byte.
"""
import sys, os, json, itertools, datetime
import numpy as np, pandas as pd
from scipy import stats
out, sai = sys.argv[1:3]
DATA = sys.argv[3] if len(sys.argv) > 3 else os.environ.get('F3_DATA_RODADA', '')
if not DATA: sys.exit('informe a data da rodada (AAAA-MM-DD) como 3º argumento ou em F3_DATA_RODADA')
DATA = datetime.date.fromisoformat(DATA).isoformat()
b = pd.read_parquet(f'{out}/base_projeto.parquet').set_index('cd_sipra')
M = 10.0; ALTA = 0.50; ITENS = ['agua','esgoto','banheiro','lixo']; NUCLEO_TESTE = ['agua','esgoto','lixo']
rng = np.random.default_rng(20261109)

def classe(D, m):
    return np.select([D > m, D < -m, D.notna()], ['pior','melhor','igual'], default=None)

def monta(b, ent='forma', m=M, univ='univ_principal', filtro=None, sufixo_p='', itens=ITENS, agua_item='agua'):
    """Diferencial e classe por item. Retorna DataFrame por projeto."""
    x = b[b[univ] & b.tem_perimetro & b.n_end.gt(0)].copy()
    if filtro is not None: x = x[filtro(x)]
    o = pd.DataFrame(index=x.index)
    for it in itens:
        src = agua_item if it == 'agua' else it
        p = {k: x[f'{src}_{k}{sufixo_p}'] if f'{src}_{k}{sufixo_p}' in x else x[f'{src}_{k}'] for k in ['lo','cen','hi']}
        e = {k: x[f'E_{ent}__{src}_{k}'] for k in ['lo','cen','hi']}
        D = {k: (p[k] - e[k]) * 100 for k in p}
        valido = x[f'{src}_semdado'].le(0.5) & x[f'{src}_domdado'].ge(10) & D['cen'].notna()
        c = pd.Series(classe(D['cen'], m), index=x.index)
        muda = pd.Series(classe(D['lo'], m), index=x.index) != pd.Series(classe(D['hi'], m), index=x.index)
        c = c.where(~muda, 'indefinido')
        c = c.where(x[f'{src}_domdado'].ge(10), 'indefinido')
        c = c.where(x[f'{src}_semdado'].le(0.5))           # mais de 50% do peso sem dado: sai do item
        o[f'p_{it}'] = p['cen'] * 100; o[f'E_{it}'] = e['cen'] * 100
        o[f'D_{it}'] = D['cen'].where(c.notna() & c.ne('indefinido'))
        o[f'D_{it}_lo'] = D['lo']; o[f'D_{it}_hi'] = D['hi']
        o[f'classe_{it}'] = c
    o['mun'] = x.mun_principal; o['regiao'] = x.regiao; o['sr'] = x.sr; o['forma_grupo'] = x.forma_grupo
    return o

def boot_mediana(D, grupos, reps=2000):
    d = pd.DataFrame({'D': D, 'g': grupos}).dropna()
    if len(d) == 0: return (np.nan, np.nan, np.nan, 0)
    gs = d.groupby('g').D.apply(np.array); arr = list(gs.values); G = len(arr)
    meds = np.empty(reps)
    for r in range(reps):
        idx = rng.integers(0, G, G)
        meds[r] = np.median(np.concatenate([arr[i] for i in idx]))
    return (float(np.median(d.D)), float(np.percentile(meds, 2.5)), float(np.percentile(meds, 97.5)), len(d))

def h2(o, itens=ITENS, reps=2000):
    rows = []
    for it in itens:
        med, lo, hi, n = boot_mediana(o[f'D_{it}'], o.mun, reps)
        cl = o[f'classe_{it}'].value_counts(normalize=False)
        rows.append({'item': it, 'n': n, 'mediana_D': med, 'ic95_lo': lo, 'ic95_hi': hi,
                     **{f'n_{k}': int(cl.get(k, 0)) for k in ['pior','igual','melhor','indefinido']}})
    return pd.DataFrame(rows)

def h1(P, alta=ALTA, itens=NUCLEO_TESTE):
    rows = []
    for a, c in itertools.combinations(itens, 2):
        d = P[[a, c]].dropna()
        A = d[a] >= alta*100; C = d[c] >= alta*100
        t = pd.crosstab(A, C).reindex(index=[False,True], columns=[False,True], fill_value=0).values
        n11, n10, n01, n00 = t[1,1], t[1,0], t[0,1], t[0,0]
        den = np.sqrt(float((n11+n10)*(n01+n00)*(n11+n01)*(n10+n00)))
        phi = (n11*n00 - n10*n01) / den if den > 0 else np.nan
        orr, pf = stats.fisher_exact([[n11, n10], [n01, n00]])
        rho, pr = stats.spearmanr(d[a], d[c])
        esp = (A.mean() * C.mean()) * len(d)
        rows.append({'par': f'{a} x {c}', 'n': len(d), 'ambos_altos': int(n11), 'esperado_indep': round(esp, 1),
                     'phi': phi, 'fisher_p': pf, 'spearman': rho, 'spearman_p': pr})
    r = pd.DataFrame(rows); r['sustenta'] = (r.phi > 0) & (r.fisher_p < 0.05)
    return r

res = {}
# ---------------- regra principal (entorno municipal com as regras mínimas da seção 4)
o = monta(b)
o.reset_index().to_csv(f'{sai}/diferencial_projeto.csv', index=False)
H2 = h2(o); H2.to_csv(f'{sai}/h2_principal.csv', index=False)
P = o[[f'p_{i}' for i in ITENS]].rename(columns=lambda c: c[2:])
H1 = h1(P); H1.to_csv(f'{sai}/h1_projetos.csv', index=False)
# H1 no entorno: uma linha por município (entorno municipal), mesma regra de carência alta
Em = monta(b, ent='mun').groupby('mun')[[f'E_{i}' for i in ITENS]].first().rename(columns=lambda c: c[2:])
H1e = h1(Em); H1e.to_csv(f'{sai}/h1_entorno.csv', index=False)
# H1 com banheiro (exploratório)
h1(P, itens=ITENS).to_csv(f'{sai}/h1_projetos_com_banheiro.csv', index=False)

# ---------------- sensibilidades (uma regra de cada vez)
sens = []
def reg(nome, oo, m=M):
    t = h2(oo, itens=[i for i in ITENS + ['esgoto_s','banheiro_s','lixo_s'] if f'D_{i}' in oo], reps=500)
    for _, r in t.iterrows():
        sens.append({'sensibilidade': nome, 'item': r['item'], 'n': r['n'], 'mediana_D': r.mediana_D, 'ic95_lo': r.ic95_lo, 'ic95_hi': r.ic95_hi,
                     'pior': r.n_pior, 'igual': r.n_igual, 'melhor': r.n_melhor, 'indefinido': r.n_indefinido})
reg('principal', o)
for ent in ['mun','fronteira','puro','rgi']: reg(f'entorno_{ent}', monta(b, ent=ent))
for pz in [0.5, 0.75, 0.9]: reg(f'pureza>={pz}', monta(b, filtro=lambda x, pz=pz: x.pureza >= pz))
reg('com_agrovila', monta(b, filtro=lambda x: x.tem_agrovila.fillna(False)))
reg('coord_nv1a3', monta(b, sufixo_p='_nv13'))
reg('sem_forma_em_branco', monta(b, filtro=lambda x: x.forma_grupo != 'Em branco'))
reg('com_reconhecimento', monta(b, univ='univ_com_reconhecimento'))
reg('universo_v04', monta(b, univ='univ_v04'))                 # universo anterior (v0.4), sensibilidade do v0.5
if b.univ_A3.any(): reg('universo_A3_inteiro', monta(b, univ='univ_A3'))   # lista do Artigo 3 sem o corte de data
for mm in [5, 15]: reg(f'margem_{mm}', monta(b, m=mm))
for ai in ['agua_a_chuva_ok','agua_b_estrito','agua_c_jmp']: reg(ai, monta(b, agua_item=ai, itens=['agua']))
for s_ in ['esgoto_s','banheiro_s','lixo_s']: reg(f'{s_}_corte_sens', monta(b, itens=[s_]))
# mesma forma de ocupação (diferencial estratificado por aglomerado e disperso)
of = o.copy()
for it in ITENS:
    of[f'D_{it}'] = b.loc[of.index, f'D_forma_{it}'].where(of[f'classe_{it}'].notna() & of[f'classe_{it}'].ne('indefinido'))
    of[f'classe_{it}'] = pd.Series(classe(of[f'D_{it}'], M), index=of.index).where(of[f'D_{it}'].notna(), of[f'classe_{it}'])
reg('mesma_forma_ocupacao', of)
# sensibilidades de 17/11 (v0.5.1). Gerador próprio, para não mudar os intervalos das demais linhas
_rng_principal, rng = rng, np.random.default_rng(20261117)
reg('sem_forma_spu', monta(b, filtro=lambda x: x.forma.fillna('').str.strip() != 'Em Obtenção - T.Coop.Tec. SPU'))
# bootstrap por componente conexa: projetos que dividem setor ficam na mesma componente (montada a partir do ps.parquet)
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
_ps = pd.read_parquet(f'{out}/ps.parquet'); _ps = _ps[(_ps.n > 0) & _ps.cd_sipra.isin(b.index)]   # 23/11: só projetos da relação
_pj = pd.Index(sorted(_ps.cd_sipra.unique())); _st = pd.Index(sorted(_ps.setor.unique()))
_i = _pj.get_indexer(_ps.cd_sipra); _j = len(_pj) + _st.get_indexer(_ps.setor)
_g = coo_matrix((np.ones(len(_ps)), (_i, _j)), shape=(len(_pj) + len(_st),) * 2)
_ncomp, _lab = connected_components(_g, directed=False)
componente = pd.Series(_lab[:len(_pj)], index=_pj)
oc = o.copy(); oc['mun'] = componente.reindex(oc.index).values      # a reamostragem passa a ser por componente
reg('bootstrap_componente', oc)
rng = _rng_principal
S = pd.DataFrame(sens); S.to_csv(f'{sai}/sensibilidades_h2.csv', index=False)
# H1 com 33% e 66%
pd.concat([h1(P, a).assign(alta=a) for a in [0.33, 0.5, 0.66]]).to_csv(f'{sai}/h1_sens_alta.csv', index=False)

# ---------------- água: marcação quando a classe muda com chuva adequada (seção 7, quarto caso)
oa = monta(b, agua_item='agua_a_chuva_ok', itens=['agua'])
marca_chuva = (o.classe_agua != oa.classe_agua.reindex(o.index)) & o.classe_agua.notna()

# ---------------- Quadro 2
med = H2.set_index('item').mediana_D
q2 = {}
q2['continuidade_plena'] = bool(all(abs(med[i]) <= M for i in NUCLEO_TESTE))
q2['desvantagem_geral'] = bool(all(med[i] > M for i in NUCLEO_TESTE) and abs(med['agua'] - np.mean([med['esgoto'], med['lixo']])) < M/2)
sinais = {}
Sm = S.pivot_table(index='sensibilidade', columns='item', values='mediana_D')
for alt in ['entorno_mun','entorno_fronteira','entorno_puro','entorno_rgi','pureza>=0.75']:
    sinais[alt] = int(sum(Sm.loc[alt, i] * Sm.loc['principal', i] < 0 for i in NUCLEO_TESTE if i in Sm.columns))   # troca de sinal: sinais opostos
sinais['agua_a_chuva_ok'] = int(Sm.loc['agua_a_chuva_ok','agua'] * Sm.loc['principal','agua'] < 0)
q2['muda_de_sinal'] = bool(any(v >= 2 for k, v in sinais.items() if k != 'agua_a_chuva_ok'))
q2['trocas_de_sinal'] = sinais

# ---------------- perfis (seção 9)
perf = []
for it in ITENS:
    alta = np.where(o[f'p_{it}'] >= 50, 'alta', 'baixa')
    t = pd.crosstab(pd.Series(alta, index=o.index, name='carencia'), o[f'classe_{it}'])
    t['item'] = it; perf.append(t.reset_index())
pd.concat(perf).to_csv(f'{sai}/perfis.csv', index=False)
# por região, com a cobertura ao lado (regra da seção 11)
rel = b[b.univ_principal]
cob = rel.assign(regiao_sr=rel.regiao).groupby('regiao').apply(lambda g: pd.Series({'projetos': len(g)}))
reg_rows = []
for r_, g in o.groupby('regiao'):
    for it in ITENS:
        med_, lo_, hi_, n_ = boot_mediana(g[f'D_{it}'], g.mun, 500)
        reg_rows.append({'regiao': r_, 'item': it, 'n': n_, 'mediana_D': med_, 'ic95_lo': lo_, 'ic95_hi': hi_})
R = pd.DataFrame(reg_rows)
# cobertura por região (relação inteira do universo principal, pela Superintendência não disponível: usa região dos endereços quando há perímetro)
R.to_csv(f'{sai}/h2_por_regiao.csv', index=False)

# ---------------- matriz de indicadores para o Artigo 3 (por projeto; sem ordenação)
mat = o[[c for c in o.columns if c.startswith(('p_','E_','D_','classe_')) and not c.endswith(('_lo','_hi'))]].copy()
mat = mat.join(b[['pureza','frac_agrovila','marca_coord','n_end','agua_chuva_cen','apoio_B_cen','apoio_C_cen','nao_encanada_cen',
                  'agua_a_chuva_ok_cen','agua_b_estrito_cen','agua_c_jmp_cen','regiao','sr','forma_grupo','fase','idade_2022']])
mat['marca_agua_chuva'] = marca_chuva
for c in ['agua_chuva_cen','apoio_B_cen','apoio_C_cen','nao_encanada_cen','agua_a_chuva_ok_cen','agua_b_estrito_cen','agua_c_jmp_cen']:
    mat[c] = mat[c] * 100
mat.sort_index().reset_index().to_csv(f'{sai}/matriz_indicadores_A3.csv', index=False, float_format='%.2f')

# ---------------- descritivas: 8.5 fase por idade; 8.1 agrovilas fora de perímetro
u = b[b.univ_principal].copy()
u['faixa_idade'] = pd.cut(u.idade_2022, [-1, 5, 10, 15, 25, 100], labels=['<5','5-10','10-15','15-25','25+'])
pd.crosstab(u.faixa_idade, u.fase, margins=True).to_csv(f'{sai}/fase_por_idade.csv')
st = pd.read_parquet(f'{out}/setores.parquet').drop_duplicates('CD_SETOR'); ps = pd.read_parquet(f'{out}/ps.parquet')
ag = st[st.CD_TIPO.fillna('0').astype(int).eq(8)].copy(); ag['com_endereco_em_perimetro'] = ag.CD_SETOR.isin(set(ps.setor[ps.n > 0]))
ag['regiao'] = ag.CD_REGIAO.map({'1':'Norte','2':'Nordeste','3':'Sudeste','4':'Sul','5':'Centro-Oeste'})
ag.groupby('regiao').com_endereco_em_perimetro.agg(['size','sum']).rename(columns={'size':'setores_agrovila','sum':'com_endereco_em_perimetro'}).assign(
    sem_perimetro=lambda t: t.setores_agrovila - t.com_endereco_em_perimetro).to_csv(f'{sai}/agrovilas_fora_perimetro.csv')

resumo = {'data': DATA, 'margem': M, 'entorno_principal': 'rural do município por forma de ocupação, ponderado pela composição do projeto; região imediata da mesma forma abaixo de 30 domicílios (v0.5.1, decisão de 17/11)',
          'projetos_universo_principal': int(b.univ_principal.sum()), 'com_perimetro': int((b.univ_principal & b.tem_perimetro).sum()),
          'com_endereco_cnefe': int(len(o)), 'H2': H2.to_dict('records'), 'H1_projetos': H1.to_dict('records'),
          'H1_entorno': H1e.to_dict('records'), 'quadro2': q2, 'marca_agua_chuva': int(marca_chuva.sum()),
          'acesso': 'não calculado nesta rodada (SNV e OpenStreetMap ainda não processados)'}
json.dump(resumo, open(f'{sai}/resumo.json', 'w'), ensure_ascii=False, indent=1, default=str)
pd.set_option('display.width', 200)
print(H2.round(2).to_string()); print(H1.round(3).to_string()); print(H1e.round(3).to_string()); print(json.dumps(q2, default=str))
print(S.round(2).to_string())
