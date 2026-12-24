"""F3, passo 12 (29/11/2026): duas medidas pedidas na revisão do Artigo 2 (versão RESR).

1. Gradiente com amostra constante: mediana de D em cada escala do entorno (vizinhança imediata,
   anéis de 2, 5 e 10 km e entorno principal), calculada só nos projetos que têm D definido em
   TODAS as escalas, item a item. Separa o efeito da escala do efeito da composição dos projetos.
2. Limites da contaminação (estilo Manski): sem supor que os vizinhos misturados no setor tenham
   a carência do entorno, a carência verdadeira do projeto fica entre
       max(0, (p - c) / (1 - c))   e   min(1, p / (1 - c)),   com c = 1 - pureza,
   e o diferencial verdadeiro entre esses limites menos e. Relata a mediana dos limites.
1b. Na amostra constante, também a distribuição de D por escala, a parte com D < 0, = 0 e > 0, a diferença
   pareada contra o entorno principal e a parte dos projetos que troca de sinal ou de classe entre as escalas.

Entradas: os base_projeto.parquet das rodadas do passo 4. A rodada principal guarda a vizinhança
imediata em E_fronteira__; cada rodada de anel (README, "passos 4 e 5 com o anel no lugar da
fronteira") guarda o anel em E_fronteira__ da sua work.

Uso: python3 -I f3_12_amostra_constante_limites.py <saida_dir> <work_principal> <work_anel2> <work_anel5> <work_anel10>
"""
import sys
import numpy as np, pandas as pd

sai, w_pr, w2, w5, w10 = sys.argv[1:6]
M = 10.0
ITENS = ['agua', 'esgoto', 'lixo']
rng = np.random.default_rng(20261129)


def classe(D, m):
    return np.select([D > m, D < -m, D.notna()], ['pior', 'melhor', 'igual'], default=None)


def monta(b, ent):
    """Mesma regra do monta() do f3_05 (universo principal, item a item)."""
    x = b[b['univ_principal'] & b.tem_perimetro & b.n_end.gt(0)].copy()
    o = pd.DataFrame(index=x.index)
    for it in ITENS:
        p = {k: x[f'{it}_{k}'] for k in ['lo', 'cen', 'hi']}
        e = {k: x[f'E_{ent}__{it}_{k}'] for k in ['lo', 'cen', 'hi']}
        D = {k: (p[k] - e[k]) * 100 for k in p}
        c = pd.Series(classe(D['cen'], M), index=x.index)
        muda = pd.Series(classe(D['lo'], M), index=x.index) != pd.Series(classe(D['hi'], M), index=x.index)
        c = c.where(~muda, 'indefinido')
        c = c.where(x[f'{it}_domdado'].ge(10), 'indefinido')
        c = c.where(x[f'{it}_semdado'].le(0.5))
        o[f'D_{it}'] = D['cen'].where(c.notna() & c.ne('indefinido'))
        o[f'p_{it}'] = p['cen']
        o[f'E_{it}'] = e['cen']
    o['mun'] = x.mun_principal
    o['pureza'] = x.pureza
    return o


def boot(D, g, reps=500):
    d = pd.DataFrame({'D': D, 'g': g}).dropna()
    if d.empty:
        return np.nan, np.nan, np.nan, 0
    arr = list(d.groupby('g').D.apply(np.array).values)
    G = len(arr)
    meds = [np.median(np.concatenate([arr[i] for i in rng.integers(0, G, G)])) for _ in range(reps)]
    return float(np.median(d.D)), float(np.percentile(meds, 2.5)), float(np.percentile(meds, 97.5)), len(d)


def le(w):
    return pd.read_parquet(f'{w}/base_projeto.parquet').set_index('cd_sipra')


bp = le(w_pr)
escalas = {
    'vizinhanca_imediata': monta(bp, 'fronteira'),
    'anel_2km': monta(le(w2), 'fronteira'),
    'anel_5km': monta(le(w5), 'fronteira'),
    'anel_10km': monta(le(w10), 'fronteira'),
    'principal': monta(bp, 'forma'),
}

# 1. amostra constante
rows = []
for it in ITENS:
    comum = None
    for o in escalas.values():
        ok = set(o.index[o[f'D_{it}'].notna()])
        comum = ok if comum is None else comum & ok
    comum = sorted(comum)
    for nome, o in escalas.items():
        oo = o.loc[comum]
        med, lo, hi, n = boot(oo[f'D_{it}'], oo.mun)
        med_all = float(o[f'D_{it}'].median())
        rows.append({'item': it, 'escala': nome, 'n_comum': n, 'mediana_D_comum': med,
                     'ic95_lo': lo, 'ic95_hi': hi,
                     'n_todos': int(o[f'D_{it}'].notna().sum()), 'mediana_D_todos': med_all})
pd.DataFrame(rows).to_csv(f'{sai}/amostra_constante_escalas.csv', index=False, float_format='%.2f', lineterminator='\n')

# 1b. comparação pareada na amostra constante: cada escala contra o entorno principal, projeto a projeto.
# Como p é o mesmo nas duas rodadas, D_escala - D_principal = e_principal - e_escala.
par = []
for it in ITENS:
    comum = None
    for o in escalas.values():
        ok = set(o.index[o[f'D_{it}'].notna()])
        comum = ok if comum is None else comum & ok
    comum = sorted(comum)
    Dp = escalas['principal'].loc[comum, f'D_{it}']
    for nome, o in escalas.items():
        De = o.loc[comum, f'D_{it}']
        dif = De - Dp
        par.append({'item': it, 'escala': nome, 'n_comum': len(comum),
                    'D_p25': float(De.quantile(.25)), 'D_mediana': float(De.median()), 'D_p75': float(De.quantile(.75)),
                    'pct_D_neg': float((De < 0).mean() * 100), 'pct_D_zero': float((De == 0).mean() * 100),
                    'pct_D_pos': float((De > 0).mean() * 100), 'pct_D_acima_m': float((De > M).mean() * 100),
                    'mediana_dif_pareada_vs_principal': float(dif.median()),
                    'pct_troca_sinal_vs_principal': float((np.sign(De) != np.sign(Dp)).mean() * 100),
                    'pct_troca_classe_vs_principal': float((pd.Series(classe(De, M), index=De.index)
                                                            != pd.Series(classe(Dp, M), index=Dp.index)).mean() * 100)})
pd.DataFrame(par).to_csv(f'{sai}/amostra_constante_pareado.csv', index=False, float_format='%.2f', lineterminator='\n')

# 2. limites da contaminação (entorno principal)
o = escalas['principal']
lim = []
for it in ITENS:
    v = o[o[f'D_{it}'].notna()].copy()
    c = (1 - v.pureza).clip(0, 0.999)
    p = v[f'p_{it}']
    p_lo = ((p - c) / (1 - c)).clip(lower=0)
    p_hi = (p / (1 - c)).clip(upper=1)
    D_lo = (p_lo - v[f'E_{it}']) * 100
    D_hi = (p_hi - v[f'E_{it}']) * 100
    for nome, filtro in [('todos', v.pureza.notna()), ('pureza>=0.75', v.pureza.ge(0.75))]:
        f = filtro.fillna(False)
        lim.append({'item': it, 'grupo': nome, 'n': int(f.sum()),
                    'mediana_D_medido': float(v.loc[f, f'D_{it}'].median()),
                    'mediana_D_lim_inf': float(D_lo[f].median()),
                    'mediana_D_lim_sup': float(D_hi[f].median()),
                    'largura_mediana_pp': float((D_hi - D_lo)[f].median()),
                    'pct_pior_lim_inf': float((D_lo[f] > M).mean() * 100),
                    'pct_pior_lim_sup': float((D_hi[f] > M).mean() * 100)})
pd.DataFrame(lim).to_csv(f'{sai}/limites_contaminacao.csv', index=False, float_format='%.2f', lineterminator='\n')

# cobertura da sensibilidade de pureza em famílias
if 'familias' in bp:
    u = bp[bp['univ_principal'] & bp.tem_perimetro & bp.n_end.gt(0)]
    fam = u.familias.fillna(0)
    print('pureza>=0.75: projetos', int(u.pureza.ge(0.75).sum()), 'de', len(u),
          '| famílias', round(100 * fam[u.pureza.ge(0.75)].sum() / fam.sum(), 1), '%')
