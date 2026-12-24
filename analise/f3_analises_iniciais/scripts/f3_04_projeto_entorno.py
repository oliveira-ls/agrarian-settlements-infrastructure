"""F3, passo 4: carência por projeto (seção 3), pureza (seção 5), entorno (seção 4) e diferencial (seção 7).
Uso: python3 -I f3_04_projeto_entorno.py <work_dir>
"""
import sys, os
import numpy as np, pandas as pd
out = sys.argv[1]
rel = pd.read_parquet(f'{out}/relacao.parquet')
st = pd.read_parquet(f'{out}/setores.parquet').rename(columns={'CD_SETOR':'setor'})
# 23/11 (v0.5.3): a malha guarda 914 setores em mais de uma feição (4.681 linhas a mais). Os atributos são iguais entre
# as partes; sem tirar as repetições, o merge abaixo repetia a carência do setor uma vez por parte.
st = st.drop_duplicates('setor')
st['CD_SIT'] = st.CD_SIT.fillna('0').astype(int); st['CD_TIPO'] = st.CD_TIPO.fillna('0').astype(int)   # a malha do geoftp traz nulo nos 2 pseudo-setores de lagoa do RS
ps = pd.read_parquet(f'{out}/ps.parquet'); sN = pd.read_parquet(f'{out}/setor_N.parquet')
fr = pd.read_parquet(f'{out}/fronteira.parquet').rename(columns={'CD_SETOR':'setor'})
cs = pd.read_parquet(f'{out}/carencia_setor.parquet')
ITENS = ['agua','agua_a_chuva_ok','agua_b_estrito','agua_c_jmp','agua_chuva','esgoto','esgoto_s','banheiro','banheiro_s',
         'lixo','lixo_s','apoio_B','apoio_C','nao_encanada']
cs = cs.merge(st[['setor','CD_SIT','CD_TIPO','CD_MUN','CD_RGI','CD_UF','CD_REGIAO','toca_perimetro']], on='setor', how='left')

# ---- seção 3: peso f(s,j) = n(s,j)/N(s)
ps = ps.merge(sN, on='setor', how='left')
ps['f'] = ps.n / ps.N
ps = ps.merge(cs, on='setor', how='left')

def agrega(df, w, grp, itens=ITENS):
    """Média ponderada das proporções dos setores por item (central, limites) e peso sem dado."""
    o = {}
    for it in itens:
        sd = df[f'{it}__sem_dado'].fillna(True) | df[f'{it}__den'].isna()
        ok = ~sd
        for b in ['lo','cen','hi']:
            p = (df[f'{it}__{b}'] / df[f'{it}__den']).where(ok)
            o[f'{it}_{b}'] = (p * w).where(ok).groupby(df[grp]).sum() / w.where(ok).groupby(df[grp]).sum()
        o[f'{it}_semdado'] = w.where(sd, 0).groupby(df[grp]).sum() / w.groupby(df[grp]).sum()
        o[f'{it}_domdado'] = (df.f.fillna(1) * df[f'{it}__den']).where(ok, 0).groupby(df[grp]).sum() if 'f' in df else np.nan
    return pd.DataFrame(o)

pj = agrega(ps, ps.n.astype(float), 'cd_sipra')
pj['n_end'] = ps.groupby('cd_sipra').n.sum()
pj['pureza'] = (ps.n * ps.f).groupby(ps.cd_sipra).sum() / pj.n_end
pj['frac_nv_alto'] = ps.groupby('cd_sipra').n_nv_alto.sum() / pj.n_end
pj['marca_coord'] = pj.frac_nv_alto > 0.20
pj['tem_agrovila'] = ps.assign(a=ps.CD_TIPO.eq(8)).groupby('cd_sipra').a.any()
pj['frac_agrovila'] = ps.n.where(ps.CD_TIPO.eq(8), 0).groupby(ps.cd_sipra).sum() / pj.n_end
# sensibilidade: só coordenadas de nível 1 a 3
ps13 = ps[ps.n13 > 0].copy(); ps13['f'] = ps13.n13 / ps13.N13
pj13 = agrega(ps13, ps13.n13.astype(float), 'cd_sipra', ['agua','esgoto','banheiro','lixo'])

# ---- seção 4: entorno. Setor elegível: rural (CD_SIT 5 a 8), tipo não especial (CD_TIPO 0), nenhum endereço em perímetro
dentro = set(ps.setor[ps.n > 0])
cs['eleg'] = cs.CD_SIT.isin([5,6,7,8]) & cs.CD_TIPO.eq(0) & ~cs.setor.isin(dentro)
el = cs[cs.eleg].copy()
# sensibilidade (23/11): se a work tiver setores_fora_do_entorno.parquet (coluna setor), eles saem de todas as versões
# de entorno. Na rodada principal o arquivo não existe e nada muda.
if os.path.exists(f'{out}/setores_fora_do_entorno.parquet'):
    el = el[~el.setor.isin(set(pd.read_parquet(f'{out}/setores_fora_do_entorno.parquet').setor))].copy()

def pool(df, keys):
    o = {}
    for it in ITENS:
        ok = ~(df[f'{it}__sem_dado'].fillna(True))
        g = df[ok].groupby(keys)
        for b in ['lo','cen','hi']:
            o[f'{it}_{b}'] = g[f'{it}__{b}'].sum() / g[f'{it}__den'].sum()
        o[f'{it}_domdado'] = g[f'{it}__den'].sum()
    return pd.DataFrame(o)
mun = pool(el, 'CD_MUN'); rgi = pool(el, 'CD_RGI')
mun_puro = pool(el[~el.toca_perimetro], 'CD_MUN')
el['forma'] = np.where(el.CD_SIT.eq(8), 'disperso', 'aglomerado')
mun_forma = pool(el, ['CD_MUN','forma'])
# peso de cada município no projeto: endereços do projeto no município
wm = ps.groupby(['cd_sipra','CD_MUN']).n.sum(); wm = wm / wm.groupby(level=0).transform('sum')
def entorno_mun(tab, fallback=None):
    o = {}
    for it in ITENS:
        cols = [f'{it}_{b}' for b in ['lo','cen','hi']]
        t = tab[cols + [f'{it}_domdado']]
        x = wm.to_frame('w').join(t, on='CD_MUN')
        if fallback is not None:   # região imediata quando o entorno municipal tem < 30 domicílios com dado
            r = ps[['cd_sipra','CD_MUN','CD_RGI']].drop_duplicates(['cd_sipra','CD_MUN']).set_index(['cd_sipra','CD_MUN']).CD_RGI
            fb = fallback[cols].reindex(r.values); fb.index = r.index
            small = x[f'{it}_domdado'].fillna(0) < 30
            x.loc[small, cols] = fb.loc[x.index[small]].values
        for c in cols:
            ok = x[c].notna()
            o[c] = (x[c]*x.w).where(ok).groupby(level=0).sum() / x.w.where(ok).groupby(level=0).sum()
    return pd.DataFrame(o)
E = {'mun': entorno_mun(mun, rgi), 'puro': entorno_mun(mun_puro, rgi), 'rgi': None}
# região imediata pura
wr = ps.groupby(['cd_sipra','CD_RGI']).n.sum(); wr = wr / wr.groupby(level=0).transform('sum')
o = {}
for c in [f'{it}_{b}' for it in ITENS for b in ['lo','cen','hi']]:
    x = wr.to_frame('w').join(rgi[[c]], on='CD_RGI'); ok = x[c].notna()
    o[c] = (x[c]*x.w).where(ok).groupby(level=0).sum() / x.w.where(ok).groupby(level=0).sum()
E['rgi'] = pd.DataFrame(o)
# fronteira direta: setores elegíveis que tocam o perímetro do próprio projeto (100 m)
fe = fr.merge(el, on='setor')
fe = fe[fe.setor.map(sN.set_index('setor').N).fillna(0) > 0]   # 23/11 (v0.5.3): setor de fronteira com domicílio do CNEFE
Ef = pool(fe, 'cd_sipra')
for it in ITENS:   # entorno de fronteira com menos de 30 domicílios com dado fica sem valor (mesmo piso da seção 4)
    Ef.loc[Ef[f'{it}_domdado'] < 30, [f'{it}_lo', f'{it}_cen', f'{it}_hi']] = np.nan
E['fronteira'] = Ef
# entorno escolhido em 17/11 (v0.5.1): rural do município por forma de ocupação,
# ponderado pela composição do próprio projeto; região imediata da mesma forma abaixo de 30 domicílios com dado
rgi_forma = pool(el, ['CD_RGI', 'forma'])
ps['forma'] = np.where(ps.CD_SIT.eq(8), 'disperso', 'aglomerado')
def entorno_forma():
    w = ps.groupby(['cd_sipra', 'forma', 'CD_MUN', 'CD_RGI']).n.sum().rename('w').reset_index()
    a = w.groupby(['cd_sipra', 'forma']).w.sum()
    a = (a / a.groupby(level=0).transform('sum')).rename('a')           # a(j) e 1 - a(j)
    w['w'] = w.w / w.groupby(['cd_sipra', 'forma']).w.transform('sum')  # peso de cada município dentro da forma
    o = {}
    for it in ITENS:
        cols = [f'{it}_{b}' for b in ['lo', 'cen', 'hi']]
        x = w.join(mun_forma[cols + [f'{it}_domdado']], on=['CD_MUN', 'forma'])
        fb = w.join(rgi_forma[cols], on=['CD_RGI', 'forma'])
        small = x[f'{it}_domdado'].fillna(0) < 30
        x.loc[small, cols] = fb.loc[small, cols].values
        for c in cols:
            ok = x[c].notna()
            num = (x[c] * x.w).where(ok).groupby([x.cd_sipra, x.forma]).sum()
            den = x.w.where(ok).groupby([x.cd_sipra, x.forma]).sum()
            ef = (num / den).replace([np.inf, -np.inf], np.nan).dropna()
            aa = a.reindex(ef.index)                                     # forma sem entorno: peso redistribuído
            o[c] = (ef * aa).groupby(level=0).sum() / aa.groupby(level=0).sum()
    return pd.DataFrame(o)
E['forma'] = entorno_forma()
# mesma forma de ocupação: parte do PA em setor disperso (CD_SIT 8) contra rural disperso; o resto contra aglomerado rural
ps['forma'] = np.where(ps.CD_SIT.eq(8), 'disperso', 'aglomerado')
ps['k'] = ps.cd_sipra + '|' + ps.forma
pf = agrega(ps, ps.n.astype(float), 'k', ['agua','esgoto','banheiro','lixo'])
pf['n'] = ps.groupby('k').n.sum()
pf['cd_sipra'] = pf.index.str.split('|').str[0]; pf['forma'] = pf.index.str.split('|').str[1]
wmf = ps.groupby(['k','CD_MUN']).n.sum(); wmf = wmf / wmf.groupby(level=0).transform('sum')
Dforma = {}
for it in ['agua','esgoto','banheiro','lixo']:
    x = wmf.to_frame('w').reset_index(); x['forma'] = x.k.str.split('|').str[1]
    x = x.join(mun_forma[[f'{it}_cen']], on=['CD_MUN','forma']); ok = x[f'{it}_cen'].notna()
    e = (x[f'{it}_cen']*x.w).where(ok).groupby(x.k).sum() / x.w.where(ok).groupby(x.k).sum()
    dd = (pf[f'{it}_cen'] - e) * 100
    ok = dd.notna()
    Dforma[it] = (dd * pf.n).where(ok).groupby(pf.cd_sipra).sum() / pf.n.where(ok).groupby(pf.cd_sipra).sum()
Dforma = pd.DataFrame(Dforma).add_prefix('D_forma_')

# ---- base final por projeto
b = rel.set_index('cd_sipra')[['nome','municipio','sr','fase','forma','forma_grupo','data_criacao','idade_2022','familias','capacidade',
                                'area_ha','univ_principal','univ_v04','univ_v05','univ_A3','univ_com_outras','univ_com_reconhecimento','tem_perimetro']]
b = b.join(pj, how='left').join(pj13.add_suffix('_nv13'), how='left').join(Dforma, how='left')
for nome, e in E.items():
    b = b.join(e[[c for c in e.columns if not c.endswith('domdado')]].add_prefix(f'E_{nome}__'), how='left')
uf_reg = {'1':'Norte','2':'Nordeste','3':'Sudeste','4':'Sul','5':'Centro-Oeste'}
reg = ps.groupby(['cd_sipra','CD_REGIAO']).n.sum().reset_index().sort_values('n').drop_duplicates('cd_sipra', keep='last').set_index('cd_sipra').CD_REGIAO
b['regiao'] = reg.map(uf_reg)
mp = ps.groupby(['cd_sipra','CD_MUN']).n.sum().reset_index().sort_values('n').drop_duplicates('cd_sipra', keep='last').set_index('cd_sipra').CD_MUN
b['mun_principal'] = mp
b.index.name = 'cd_sipra'
b.reset_index().to_parquet(f'{out}/base_projeto.parquet', index=False)
u = b[b.univ_principal & b.tem_perimetro]
print('universo principal com perímetro:', len(u), '| com endereço do CNEFE:', int(u.n_end.gt(0).sum()))
print('com >=10 dom. com dado (água):', int((u.agua_domdado >= 10).sum()), '| pureza mediana:', round(u.pureza.median(), 3))
print('entorno municipal disponível (água):', int(u['E_mun__agua_cen'].notna().sum()), '| fronteira:', int(u['E_fronteira__agua_cen'].notna().sum()))
