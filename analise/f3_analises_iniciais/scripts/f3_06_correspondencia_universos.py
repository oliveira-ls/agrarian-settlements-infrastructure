"""F3, passo 6: correspondência dos universos do Artigo 2 e do Artigo 3 (7.134 projetos).

Duas colunas de universo do Artigo 2: v0.4 (09/11, formas principais e em branco) e v0.5 (10/11, lista do Artigo 3
com criação até 31/07/2022, universo vigente). As colunas situacao e motivo comparam o v0.4 com o Artigo 3 e
documentam a passagem do v0.4 para o v0.5.

Uso:
  python3 -I f3_06_correspondencia_universos.py <pasta_insumos_artigo_03> <matriz_indicadores_A3.csv> <saida.csv>

<pasta_insumos_artigo_03> = data/processed/artigo_03/insumos/ do repositório, com
  sipra_projetos.csv, uf_geografica.csv, recorte_por_assentamento.csv e estados_por_projeto.json.
<matriz_indicadores_A3.csv> = saída do passo 5 (coluna n_end: endereços do CNEFE no Artigo 2).
"""
import sys, csv, json, datetime as dt

ins, mat_p, out_p = sys.argv[1:4]


def tabela(path, chave='cd_sipra'):
    with open(path, encoding='utf-8', newline='') as fh:
        return {r[chave]: r for r in csv.DictReader(fh)}


S = tabela(f'{ins}/sipra_projetos.csv')
PER = set(tabela(f'{ins}/uf_geografica.csv'))
REC = tabela(f'{ins}/recorte_por_assentamento.csv')
MAT = tabela(mat_p)
A3 = {u['id'] for u in json.load(open(f'{ins}/estados_por_projeto.json', encoding='utf-8'))['unidades']}

PRINC = ['Desapropriação', 'Arrecadação', 'Compra e Venda', 'Cessão', 'Doação']
CENSO = dt.date(2022, 7, 31)


def ate_censo(o):
    try:
        d, m, a = o.get('data_criacao', '').split('/')
        return dt.date(int(a), int(m), int(d)) <= CENSO
    except ValueError:
        return False


def forma(o):
    return (o.get('forma_obtencao') or '').strip()


def grupo(o):
    f = forma(o)
    if f in PRINC: return 'principal'
    if f == '': return 'em branco'
    if f == 'Reconhecimento': return 'Reconhecimento'
    if f.startswith('Em Obtenção'): return 'Em Obtenção'
    return 'outras'


# Universo do Artigo 2 (v0.4, seção 2): formas principais e em branco, criados até a data do Censo
A2 = {c for c, o in S.items() if (forma(o) in PRINC or forma(o) == '') and ate_censo(o)}


def motivo(c, o, em2, em3, per):
    if em2 and em3:
        return 'ambos', ''
    if em3:
        if not ate_censo(o): return 'so_A3', 'criado depois de 31/07/2022 (fora do v0.4)'
        g = grupo(o)
        if g == 'Em Obtenção': return 'so_A3', 'forma Em Obtenção (fora do v0.4, seção 2)'
        if g == 'outras': return 'so_A3', 'outras formas de obtenção ([decidir] no v0.4, seção 2)'
        if g == 'Reconhecimento': return 'so_A3', 'Reconhecimento (sensibilidade no v0.4)'
        return 'so_A3', 'a verificar'
    if not per:
        return 'so_A2_sem_perimetro', 'sem perímetro público: entra só na análise de cobertura (8.1)'
    r = REC.get(c)
    if r is None: return 'so_A2', 'fora do recorte do Artigo 3 (a verificar)'
    if float(r['dom']) < 10:
        return 'so_A2', 'menos de 10 domicílios no Artigo 3 (piso no universo do A3; no A2 o piso vale por item)'
    return 'so_A2', 'a verificar com o Pedro (perímetro e 10+ domicílios no recorte do A3)'


def esc(v):
    v = '' if v is None else str(v)
    return '"' + v.replace('"', '""') + '"' if any(ch in v for ch in '",\n') else v


CAB = ['cd_sipra', 'nome', 'municipio', 'prefixo', 'forma_obtencao', 'grupo_forma_v04', 'data_criacao',
       'criado_ate_31_07_2022', 'tem_perimetro', 'universo_A2_v04', 'universo_A2_v05', 'universo_A3_7134', 'conjunto_a3_recorte',
       'domicilios_A3', 'enderecos_cnefe_A2', 'situacao', 'motivo']
sn = lambda b: 'sim' if b else 'não'
linhas, contagem = [','.join(CAB)], {}
for c in sorted(A2 | A3):
    o, r, m = S.get(c, {}), REC.get(c), MAT.get(c)
    em2, em3, per = c in A2, c in A3, c in PER
    sit, mot = motivo(c, o, em2, em3, per)
    contagem[(sit, mot)] = contagem.get((sit, mot), 0) + 1
    linhas.append(','.join(esc(v) for v in [
        c, o.get('nome'), o.get('municipio'), o.get('prefixo'), forma(o), grupo(o), o.get('data_criacao'),
        sn(ate_censo(o)), sn(per), sn(em2), sn(em3 and ate_censo(o)), sn(em3),
        r['conjunto_a3'] if r else '', r['dom'] if r else '', m['n_end'] if m else '', sit, mot]))
with open(out_p, 'w', encoding='utf-8', newline='') as fh:
    fh.write('\n'.join(linhas) + '\n')

print(f'linhas: {len(linhas) - 1} | A2 v0.4: {len(A2)} (com perímetro: {len(A2 & PER)}) | A2 v0.5: {sum(1 for c in A3 if ate_censo(S.get(c, {})))} | A3: {len(A3)}')
for (sit, mot), n in sorted(contagem.items(), key=lambda kv: -kv[1]):
    print(f'{n:6d}  {sit}  {mot}')
