"""F3, passo 3: carência por setor, com o tratamento do sigilo da seção 3 (decisão 3, 28/10).
"X" vale 1 ou 2. Recuperação exata por subtração quando o total do setor vem de um grupo sem "X";
o que restar recebe 1,5 (central), com limites 1 e 2 (apertados pelo resíduo quando há total).
Uso: python3 -I f3_03_carencia_setor.py <work_dir>   (lê dom2.parquet; grava carencia_setor.parquet)
"""
import sys
import numpy as np, pandas as pd
out = sys.argv[1]
d = pd.read_parquet(f'{out}/dom2.parquet').set_index('setor')
V = lambda *n: [f'V{i:05d}' for i in n]
X = d.isin(['X']); val = d.mask(X).apply(pd.to_numeric).fillna(0)
nx = X.astype(int)

GRUPOS = {'fonte': V(*range(111,119)), 'canal': V(199,200,201), 'abc': V(111,463,464),
          'banheiro': V(*range(232,239)), 'esgoto': V(*range(309,317)), 'lixo': V(*range(397,403))}
# Total do setor (domicílios particulares permanentes ocupados): primeiro grupo sem "X".
# Água segue a regra do protocolo (canalização ou A+B+C); nos demais itens o mesmo total é usado (extensão, ver README).
T = pd.Series(np.nan, index=d.index)
for g in ['canal','abc','fonte','banheiro','esgoto','lixo']:
    sem_x = nx[GRUPOS[g]].sum(axis=1) == 0
    T = T.where(T.notna() | ~sem_x, val[GRUPOS[g]].sum(axis=1))

def carencia(grupo, K, peso=None):
    """Retorna contagem de carência (min, central, max) e denominador. K ⊂ grupo; peso opcional por variável (JMP)."""
    peso = peso or {}
    w = pd.Series({v: peso.get(v, 1.0 if v in K else 0.0) for v in grupo})
    G = val[grupo]; Gx = nx[grupo]
    k = Gx.sum(axis=1); R = T - G.sum(axis=1)               # resíduo a repartir entre os "X"
    tem_T = T.notna()
    # um "X" só, ou todos 1 / todos 2: recuperação exata
    todos1 = tem_T & (R == k); todos2 = tem_T & (R == 2*k)
    exato_unico = tem_T & (k == 1)
    xk = Gx.mul(w, axis=1).sum(axis=1)                       # "X" ponderados que caem na carência
    xo = Gx.mul(1 - w, axis=1).sum(axis=1)                   # "X" (ponderados) fora da carência
    base = G.mul(w, axis=1).sum(axis=1)
    cen = base + 1.5*xk; lo = base + 1.0*xk; hi = base + 2.0*xk
    # com total: aperta pelo resíduo (os "X" de fora da carência valem entre 1 e 2)
    lo_r = base + np.maximum(xk*1.0, R - 2*xo); hi_r = base + np.minimum(xk*2.0, R - 1*xo)
    lo = lo.where(~tem_T, lo_r); hi = hi.where(~tem_T, hi_r)
    ex = todos1 | todos2 | exato_unico
    v_ex = base + np.where(todos2, 2.0*xk, np.where(todos1, 1.0*xk, R*xk))   # k==1: o "X" vale R
    cen = cen.where(~ex, v_ex); lo = lo.where(~ex, v_ex); hi = hi.where(~ex, v_ex)
    cen = cen.clip(lo, hi)
    den = T.where(tem_T, G.sum(axis=1) + 1.5*k)
    sem_dado = (k == len(grupo)) & ~tem_T | (den <= 0)          # setor com tudo omitido (< 5 domicílios)
    return pd.DataFrame({'lo': lo, 'cen': cen, 'hi': hi, 'den': den, 'sem_dado': sem_dado, 'x': k > 0, 'exato': ex | (k == 0)})

F = GRUPOS['fonte']
ITENS = {
  'agua':            (F, V(115,116,117,118)),                     # corte principal: carro-pipa, chuva, rios e açudes, outra
  'agua_a_chuva_ok': (F, V(115,117,118)),                         # (a) chuva adequada
  'agua_b_estrito':  (F, V(113,114,115,116,117,118)),             # (b) poço raso e nascente também carência
  'agua_c_jmp':      (F, V(115,116,117,118), {'V00113':.5,'V00114':.5}),  # (c) metade dos poços rasos e nascentes
  'agua_chuva':      (F, V(116)),                                 # chuva em linha própria
  'esgoto':          (GRUPOS['esgoto'], V(312,313,314,315,316)),
  'esgoto_s':        (GRUPOS['esgoto'], V(313,314,315,316)),       # fossa rudimentar adequada
  'banheiro':        (GRUPOS['banheiro'], V(236,237,238)),          # sem banheiro de uso exclusivo
  'banheiro_s':      (GRUPOS['banheiro'], V(238)),
  'lixo':            (GRUPOS['lixo'], V(399,400,401,402)),          # não coletado
  'lixo_s':          (GRUPOS['lixo'], V(401,402)),
  'apoio_B':         (GRUPOS['abc'], V(463)),                      # ligado, usa outra fonte
  'apoio_C':         (GRUPOS['abc'], V(464)),                      # sem ligação à rede
  'nao_encanada':    (GRUPOS['canal'], V(201)),
}
res = {}
for nome, spec in ITENS.items():
    r = carencia(*spec); res[nome] = r
out_df = pd.concat({k: v for k, v in res.items()}, axis=1)
out_df.columns = [f'{a}__{b}' for a, b in out_df.columns]
out_df['T'] = T
out_df.reset_index().rename(columns={'index':'setor'}).to_parquet(f'{out}/carencia_setor.parquet', index=False)
a = res['agua']
print('setores:', len(d), '| com total conhecido:', int(T.notna().sum()), '| sem dado (água):', int(a.sem_dado.sum()))
print('setores com "X" na fonte:', int(a.x.sum()), '| contagem de carência exata entre eles:', f"{((a.lo==a.hi)&a.x).sum()/a.x.sum():.0%}")
cf = nx[F].sum().sum(); 
print('"X" das fontes:', int(cf))
