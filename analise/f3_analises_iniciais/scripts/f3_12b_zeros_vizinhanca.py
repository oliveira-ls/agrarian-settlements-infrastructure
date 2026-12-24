"""F3, passo 12b (16/12/2026): de onde vem a mediana nula na vizinhança imediata.
Para cada item, conta os projetos com diferencial definido na vizinhança imediata, a parte com D < 0, = 0 e > 0
e, entre os D = 0, quantos têm carência nula (p = e = 0) ou total (p = e = 1) dos dois lados.
Usa o monta() do f3_12, com a vizinhança imediata em E_fronteira__ do base_projeto.parquet da rodada principal.
Uso: python3 -I f3_12b_zeros_vizinhanca.py <saida_dir> <work_principal>
(o f3_12 precisa estar na mesma pasta deste script)
"""
import sys, os
import numpy as np, pandas as pd
sai, w_pr = sys.argv[1:3]
sdir = os.path.dirname(os.path.abspath(__file__))
M = 10.0
ITENS = ['agua', 'esgoto', 'lixo']
def classe(D, m):
    return np.select([D > m, D < -m, D.notna()], ['pior', 'melhor', 'igual'], default=None)
src = open(f'{sdir}/f3_12_amostra_constante_limites.py', encoding='utf-8').read()
exec(src[src.index('def monta'):src.index('def boot')])
b = pd.read_parquet(f'{w_pr}/base_projeto.parquet').set_index('cd_sipra')
o = monta(b, 'fronteira')
rows = []
for it in ITENS:
    v = o[o[f'D_{it}'].notna()]
    D = v[f'D_{it}']
    z = v[D == 0]
    rows.append({'item': it, 'n': len(v), 'mediana_D': float(D.median()),
                 'pct_D_neg': (D < 0).mean() * 100, 'pct_D_zero': (D == 0).mean() * 100, 'pct_D_pos': (D > 0).mean() * 100,
                 'n_zero': len(z),
                 'zero_ambos_nulos': int(((z[f'p_{it}'] == 0) & (z[f'E_{it}'] == 0)).sum()),
                 'zero_ambos_totais': int(((z[f'p_{it}'] == 1) & (z[f'E_{it}'] == 1)).sum())})
pd.DataFrame(rows).to_csv(f'{sai}/zeros_vizinhanca_imediata.csv', index=False, float_format='%.2f', lineterminator='\n')
print(pd.DataFrame(rows).to_string(index=False))
