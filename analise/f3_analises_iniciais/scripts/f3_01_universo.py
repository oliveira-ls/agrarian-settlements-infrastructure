"""F3, passo 1: universo (seção 2 do protocolo v0.4) e perímetros por projeto.
Uso: python3 -I f3_01_universo.py <relacao_sipra.csv> <Assentamento_Brasil.parquet> <work_dir> [estados_por_projeto.json]

Com o 4º argumento (lista do Artigo 3, data/processed/artigo_03/insumos/estados_por_projeto.json), o universo
principal é o do protocolo v0.5 (10/11/2026): a lista do Artigo 3 com criação até 31/07/2022. Sem ele, vale o v0.4.
"""
import sys, re
import pandas as pd, geopandas as gpd
rel_p, per_p, out = sys.argv[1:4]
lista_a3 = sys.argv[4] if len(sys.argv) > 4 else None

# Relação do SIPRA (Relatório 0227, 06/03/2026). Colunas 5 e 6 trocadas no CSV: vale a ordem do PDF
rows, sr = [], None
for l in open(rel_p, encoding='latin-1').read().splitlines():
    m = re.search(r'SR \((\d+)\)', l)
    if l.startswith('Superintend') and m: sr = int(m.group(1)); continue
    c = l.split(';')
    if len(c) >= 12 and re.fullmatch(r'[A-Z]{2}\d{7}', c[0].strip()):
        rows.append([c[0].strip(), c[1].strip(), c[2].strip(), c[3], c[4], c[5], c[6].strip(), c[7].strip(),
                     c[9].strip(), c[10].strip(), sr])
rel = pd.DataFrame(rows, columns=['cd_sipra','nome','municipio','area_ha','familias','capacidade','fase','tipo',
                                  'data_criacao','forma','sr'])
num = lambda s: pd.to_numeric(s.str.replace('.', '', regex=False).str.replace(',', '.', regex=False).str.strip(), errors='coerce')
rel['area_ha'] = num(rel.area_ha); rel['familias'] = num(rel.familias); rel['capacidade'] = num(rel.capacidade)
rel.loc[rel.cd_sipra.isin(['SP0406000','SE0046000']), 'area_ha'] = float('nan')   # áreas impossíveis
rel['data_criacao'] = pd.to_datetime(rel.data_criacao, format='%d/%m/%Y', errors='coerce')
rel = rel.drop_duplicates('cd_sipra')
print('projetos na relação:', len(rel))

PRINC = ['Desapropriação','Arrecadação','Compra e Venda','Cessão','Doação']
f = rel.forma.fillna('')
rel['forma_grupo'] = f.where(f.isin(PRINC + ['Reconhecimento','Em Obtenção','']), 'Outras')
rel.loc[rel.forma_grupo=='', 'forma_grupo'] = 'Em branco'
rel['ate_censo'] = rel.data_criacao <= '2022-07-31'
# Universo principal: formas principais + em branco (marcado); fora Reconhecimento, Em Obtenção, Outras [decidir], pós-censo
# v0.4 (09/11): formas principais + em branco; fora Reconhecimento, Em Obtenção, Outras e pós-censo
rel['univ_v04'] = rel.ate_censo & rel.forma_grupo.isin(PRINC + ['Em branco'])
rel['univ_com_outras'] = rel.ate_censo & rel.forma_grupo.isin(PRINC + ['Em branco','Outras'])
if lista_a3:
    import json
    a3 = {u['id'] for u in json.load(open(lista_a3, encoding='utf-8'))['unidades']}
    rel['univ_A3'] = rel.cd_sipra.isin(a3)                     # universo inteiro do Artigo 3 (7.134)
    rel['univ_v05'] = rel.univ_A3 & rel.ate_censo              # v0.5 (10/11): lista do Artigo 3 com criação até a data do Censo
    rel['univ_principal'] = rel.univ_v05
    print('lista do Artigo 3:', len(a3), '| no SIPRA:', int(rel.univ_A3.sum()), '| v0.5 (até 31/07/2022):', int(rel.univ_v05.sum()))
else:
    rel['univ_A3'] = False; rel['univ_v05'] = False
    rel['univ_principal'] = rel.univ_v04
# sensibilidade com Reconhecimento: o universo principal mais os projetos de Reconhecimento criados até o Censo
rel['univ_com_reconhecimento'] = rel.univ_principal | (rel.ate_censo & rel.forma_grupo.eq('Reconhecimento'))
rel['idade_2022'] = (pd.Timestamp('2022-07-31') - rel.data_criacao).dt.days / 365.25

# Perímetros: unidos pelo código do SIPRA
per = gpd.read_parquet(per_p)[['cd_sipra','geometry']]
per['cd_sipra'] = per.cd_sipra.astype(str).str.strip()
ok = per.cd_sipra.str.fullmatch(r'[A-Z]{2}\d{7}')
print('polígonos:', len(per), '| sem código válido:', int((~ok).sum()))
per = per[ok].copy()
per['geometry'] = per.geometry.make_valid()
per = per.dissolve('cd_sipra').reset_index()
print('projetos com perímetro:', len(per))
rel['tem_perimetro'] = rel.cd_sipra.isin(per.cd_sipra)
u = rel[rel.univ_principal]
print('universo principal:', len(u), '| com perímetro:', int(u.tem_perimetro.sum()),
      f'({u.tem_perimetro.mean():.1%} dos projetos, {u.loc[u.tem_perimetro,"familias"].sum()/u.familias.sum():.1%} das famílias)')
rel.to_parquet(f'{out}/relacao.parquet', index=False)
# 23/11 (v0.5.3): grava todos os perímetros válidos, inclusive os de projetos fora dos universos e os 6 sem projeto
# no SIPRA. A condição "sem endereço em perímetro" do entorno (seção 4) vale para qualquer perímetro público.
# Até 21/11 só entravam os perímetros dos universos (8.090 dos 8.096).
per.to_parquet(f'{out}/perimetros.parquet', index=False)
print('perímetros gravados (todos os válidos):', len(per), '| fora da relação:', int((~per.cd_sipra.isin(rel.cd_sipra)).sum()))
