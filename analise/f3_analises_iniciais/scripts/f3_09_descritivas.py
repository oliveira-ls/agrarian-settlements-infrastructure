"""F3, passo 9: tabelas descritivas que faltavam no manuscrito (rodada de 23/11/2026).

1. Perfis por item e grande região (seção 9 do protocolo): carência alta (p >= 50%) ou baixa × classe do diferencial.
2. Indicadores de apoio de água (seção 6): chuva em linha própria, classe B (ligado à rede, usa outra fonte),
   classe C (sem ligação à rede) e água não encanada, no assentamento (p) e no entorno principal (e), com o
   diferencial D = p - e, por grande região. Descritivo, fora dos testes.
3. Por Superintendência (seção 9; sem ordenar projetos): projetos, mediana de D e perfis por item.
4. Diferencial por faixa de idade e pela fase 07 (seção 8.5, descritivo).

Lê só a base da work (passo 4) e o diferencial do passo 5; não muda nenhuma saída anterior.
Uso: python3 -I f3_09_descritivas.py <work> <saida> [<relacao_sipra.csv>]
"""
import sys
import numpy as np, pandas as pd

work, sai = sys.argv[1:3]
b = pd.read_parquet(f'{work}/base_projeto.parquet').set_index('cd_sipra')
o = pd.read_csv(f'{sai}/diferencial_projeto.csv').set_index('cd_sipra')
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']

# ---------- 1. perfis por região
PERFIS = [('passivo_do_assentamento', 'alta', ['pior']), ('carencia_rural_compartilhada', 'alta', ['igual']),
          ('desvantagem_com_carencia_baixa', 'baixa', ['pior']), ('vantagem_relativa', None, ['melhor']),
          ('sem_carencia_relevante', 'baixa', ['igual'])]
rows = []
for it in ['agua', 'esgoto', 'lixo', 'banheiro']:
    x = o[o[f'classe_{it}'].isin(['pior', 'igual', 'melhor'])].copy()
    x['carencia'] = np.where(x[f'p_{it}'] >= 50, 'alta', 'baixa')
    for reg in ['Brasil'] + REG:
        g = x if reg == 'Brasil' else x[x.regiao == reg]
        for nome, car, cls in PERFIS:
            m = g[f'classe_{it}'].isin(cls) & (g.carencia.eq(car) if car else True)
            rows.append({'regiao': reg, 'item': it, 'perfil': nome, 'projetos': int(m.sum()),
                         'pct': 100 * m.sum() / len(g) if len(g) else np.nan, 'projetos_com_classe': len(g)})
pd.DataFrame(rows).to_csv(f'{sai}/perfis_por_regiao.csv', index=False, float_format='%.2f', lineterminator='\n')

# ---------- 2. apoio de água
u = b[b.univ_principal & b.tem_perimetro & b.n_end.gt(0)].join(o[['regiao']], rsuffix='_o')
IND = {'agua': 'água, regra principal', 'agua_chuva': 'chuva como forma principal', 'apoio_B': 'classe B: ligado à rede, usa outra fonte',
       'apoio_C': 'classe C: sem ligação à rede', 'nao_encanada': 'água não encanada'}
rows = []
for ind, rotulo in IND.items():
    ok = u[f'{ind}_semdado'].le(0.5) & u[f'{ind}_domdado'].ge(10) & u[f'E_forma__{ind}_cen'].notna()
    v = u[ok]
    p = v[f'{ind}_cen'] * 100; e = v[f'E_forma__{ind}_cen'] * 100; d = p - e
    for reg in ['Brasil'] + REG:
        m = slice(None) if reg == 'Brasil' else (v.regiao == reg).values
        rows.append({'indicador': ind, 'descricao': rotulo, 'regiao': reg, 'projetos': int(len(p[m])),
                     'mediana_p': p[m].median(), 'mediana_e': e[m].median(), 'mediana_D': d[m].median(),
                     'media_p': p[m].mean(), 'media_e': e[m].mean()})
pd.DataFrame(rows).to_csv(f'{sai}/apoio_agua.csv', index=False, float_format='%.2f', lineterminator='\n')
print(pd.DataFrame(rows).pivot_table(index=['indicador', 'regiao'], values=['projetos', 'mediana_p', 'mediana_e', 'mediana_D', 'media_p', 'media_e'], sort=False).round(1).to_string())

# ---------- 3. por Superintendência
import re
nomes = {}
if len(sys.argv) > 3:
    for l in open(sys.argv[3], encoding='latin-1').read().splitlines():
        m = re.search(r'Superintend.*?: (.*?) - SR \((\d+)\)', l)
        if m: nomes[int(m.group(2))] = m.group(1).replace('SUPERINTENDÊNCIA REGIONAL ', '').strip()
rows = []
for it in ['agua', 'esgoto', 'lixo', 'banheiro']:
    x = o[o[f'classe_{it}'].isin(['pior', 'igual', 'melhor'])]
    for sr, g in x.groupby('sr'):
        alta = g[f'p_{it}'] >= 50
        rows.append({'sr': int(sr), 'nome': nomes.get(int(sr), ''), 'item': it, 'projetos': len(g), 'mediana_D': g[f'D_{it}'].median(),
                     'pct_passivo': 100 * (alta & g[f'classe_{it}'].eq('pior')).mean(), 'pct_compartilhada': 100 * (alta & g[f'classe_{it}'].eq('igual')).mean(),
                     'pct_melhor': 100 * g[f'classe_{it}'].eq('melhor').mean()})
pd.DataFrame(rows).to_csv(f'{sai}/perfis_por_superintendencia.csv', index=False, float_format='%.2f', lineterminator='\n')

# ---------- 4. idade e fase
x = o.join(b[['idade_2022', 'fase']])
x['faixa_idade'] = pd.cut(x.idade_2022, [-1, 5, 10, 15, 25, 100], labels=['<5', '5-10', '10-15', '15-25', '25+'])
x['fase_07'] = x.fase.astype(str).str.strip().str[:2].eq('07')
rows = []
for grupo, chave in [('faixa_idade', x.faixa_idade.astype(str)), ('fase_07_com_15_anos_ou_mais', x.fase_07.where(x.idade_2022 >= 15).map({True: 'fase 07', False: 'outras fases'}))]:
    for k, g in x.groupby(chave):
        r = {'grupo': grupo, 'valor': k}
        for it in ['agua', 'esgoto', 'lixo', 'banheiro']:
            r[f'n_{it}'] = int(g[f'D_{it}'].notna().sum()); r[f'mediana_D_{it}'] = g[f'D_{it}'].median()
        rows.append(r)
pd.DataFrame(rows).to_csv(f'{sai}/diferencial_por_idade_fase.csv', index=False, float_format='%.2f', lineterminator='\n')
print(pd.DataFrame(rows).round(1).to_string(index=False))
