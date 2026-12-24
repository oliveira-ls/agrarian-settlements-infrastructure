"""A2-F3 | Seção 8.1 do protocolo A2-F2 v0.2.2: análise de cobertura dos perímetros.
Uso: python3 -I cobertura.py <relacao_sipra.csv> <Assentamento_Brasil.parquet> <saida_dir>  (saídas desta pasta: saida_dir = .)
  relacao_sipra.csv: CSV da relação de projetos do SIPRA (Relatório 0227, 06/03/2026), baixado do gov.br
    (sha256 ade16919f04918c1b0e1232afc56563a0df7ccda64b001191b3f5b87c176507b), latin-1, separador ";".
  Assentamento_Brasil.parquet: data/raw/incra_perimetros/ da v0.1-dados
    (sha256 1952bc77852cc309e30dd6fe389eeec2b9b45189a707703ab7220daaeab0cb29).
Regras (v0.2, 8.1): projetos da relação de 06/03/2026 com e sem perímetro público;
variáveis ano de criação, UF, Superintendência, capacidade, área, fase, forma de obtenção;
diferença padronizada (|d| > 0,1 = desequilíbrio); logística descritiva de "tem perímetro".
Colunas do SIPRA pela ordem do PDF: col 5 = famílias assentadas, col 6 = capacidade.
Áreas impossíveis (SP0406000, SE0046000) ficam fora das estatísticas de área.
"""
import sys, re, json
import numpy as np, pandas as pd

rows_p, per_p, out = sys.argv[1:4]
AREA_RUIM = {'SP0406000', 'SE0046000'}
PRINCIPAL = {'Desapropriação', 'Arrecadação', 'Compra e Venda', 'Cessão', 'Doação'}

def num(s):
    s = (s or '').strip().replace('.', '').replace(',', '.')
    try: return float(s)
    except ValueError: return np.nan

def ler_relacao(path):
    # o relatório mistura cabeçalhos, linhas de Superintendência e linhas de projeto
    sr, out = None, []
    for l in open(path, encoding='latin-1').read().splitlines():
        f = l.split(';')
        m = re.search(r'Superintend[eê]ncia Regional:.*SR \((\d+)\)', l)
        if m:
            sr = m.group(1); continue
        if re.match(r'^[A-Z]{2}\d{7}$', f[0].strip()):
            out.append((sr, f[:12]))
    return out

rec = []
for sr, r in ler_relacao(rows_p):
    cod = r[0].strip()
    dt = pd.to_datetime(r[9].strip(), format='%d/%m/%Y', errors='coerce')
    rec.append(dict(cod=cod, uf=cod[:2], sr=sr, area=num(r[3]), assent=num(r[4]), cap=num(r[5]),
                    fase=r[6].strip(), forma=(r[10] or '').strip() or '(branco)', criacao=dt))
d = pd.DataFrame(rec)
SR2REG = {**{k: 'N' for k in '01 14 15 17 21 25 26 27 30'.split()},
          **{k: 'NE' for k in '02 03 05 12 18 19 22 23 24 29'.split()},
          **{k: 'SE' for k in '06 07 08 20'.split()}, **{k: 'S' for k in '09 10 11'.split()},
          **{k: 'CO' for k in '04 13 16 28'.split()}}
d['regiao'] = d.sr.map(SR2REG)  # região pela Superintendência, como na tabulação de 28/10
# prefixos do código que não são UF: MB (SR 27, Marabá), SM (SR 30, Santarém), AT (SR 27/30), todos no PA;
# MF (SR 29, Médio São Francisco) cobre BA e PE e fica como categoria própria
d['uf'] = d.uf.replace({'MB': 'PA', 'SM': 'PA', 'AT': 'PA', 'MF': 'MSF (BA/PE)'})
assert d.regiao.notna().all()
d.loc[d.cod.isin(AREA_RUIM), 'area'] = np.nan
d['ano'] = d.criacao.dt.year
d['principal'] = d.forma.isin(PRINCIPAL | {'(branco)'}) & (d.criacao <= '2022-07-31')

# códigos com perímetro
if per_p.endswith('.parquet'):
    import pyarrow.parquet as pq
    sch = pq.read_schema(per_p)
    cols = [c for c in sch.names if c.lower() not in ('geometry', 'geom', 'wkb_geometry')]
    t = pq.read_table(per_p, columns=cols).to_pandas()
    pat = re.compile(r'^[A-Z]{2}\d{7}$')
    hits = {c: t[c].astype(str).str.strip().str.match(pat).mean() for c in cols}
    col = max(hits, key=hits.get)
    print('coluna de código:', col, round(hits[col], 3), '| polígonos:', len(t))
    codes = set(t[col].astype(str).str.strip())
else:
    codes = {l.strip() for l in open(per_p) if l.strip()}
d['tem_per'] = d.cod.isin(codes).astype(int)
extra = codes - set(d.cod)

def smd_cont(x, g):
    a, b = x[g == 1].dropna(), x[g == 0].dropna()
    s = np.sqrt((a.var() + b.var()) / 2)
    return (a.mean() - b.mean()) / s if s > 0 else np.nan

def smd_bin(p1, p0):
    s = np.sqrt((p1 * (1 - p1) + p0 * (1 - p0)) / 2)
    return (p1 - p0) / s if s > 0 else 0.0

def balance(df):
    g = df.tem_per
    lin = []
    for v, lab in [('ano', 'Ano de criação'), ('cap', 'Capacidade (famílias)'),
                   ('assent', 'Famílias assentadas'), ('area', 'Área (ha)')]:
        lin.append(dict(var=lab, nivel='média', com=df.loc[g == 1, v].mean(), sem=df.loc[g == 0, v].mean(),
                        smd=smd_cont(df[v], g)))
        lv = np.log1p(df[v]) if v != 'ano' else None
        if lv is not None:
            lin.append(dict(var=lab, nivel='log, média', com=lv[g == 1].mean(), sem=lv[g == 0].mean(),
                            smd=smd_cont(lv, g)))
    for v, lab in [('regiao', 'Região'), ('uf', 'UF'), ('sr', 'Superintendência'),
                   ('fase', 'Fase'), ('forma', 'Forma de obtenção')]:
        for k in sorted(df[v].dropna().unique()):
            p1 = (df.loc[g == 1, v] == k).mean(); p0 = (df.loc[g == 0, v] == k).mean()
            lin.append(dict(var=lab, nivel=k, com=p1 * 100, sem=p0 * 100, smd=smd_bin(p1, p0)))
    b = pd.DataFrame(lin)
    b['deseq'] = b.smd.abs() > 0.1
    return b

def logit(df):
    import statsmodels.api as sm
    x = pd.DataFrame({'ano_c': (df.ano - 2000) / 10, 'log_cap': np.log1p(df.cap), 'log_area': np.log1p(df.area)})
    for v, ref in [('regiao', 'NE'), ('fase', '05'), ('forma', 'Desapropriação')]:
        dm = pd.get_dummies(df[v], prefix=v, dtype=float)
        x = x.join(dm.drop(columns=[f'{v}_{ref}'], errors='ignore'))
    x = x.loc[:, x.std() > 0]
    m = pd.concat([df.tem_per, x], axis=1).dropna()
    # níveis raros (< 20 projetos) agregados para evitar separação
    keep = [c for c in x.columns if c in ('ano_c', 'log_cap', 'log_area') or m[c].sum() >= 20]
    res = sm.Logit(m.tem_per, sm.add_constant(m[keep])).fit(disp=0, maxiter=200)
    tab = pd.DataFrame({'coef': res.params, 'OR': np.exp(res.params), 'p': res.pvalues,
                        'ic_inf': np.exp(res.conf_int()[0]), 'ic_sup': np.exp(res.conf_int()[1])})
    return tab, dict(n=int(res.nobs), pseudo_r2=float(res.prsquared))

resumo = {}
for nome, df in [('todos', d), ('principal', d[d.principal])]:
    b = balance(df); b.to_csv(f'{out}/balanco_{nome}.csv', index=False)
    tab, meta = logit(df); tab.to_csv(f'{out}/logit_{nome}.csv')
    cob_reg = df.groupby('regiao').agg(projetos=('cod', 'size'), com=('tem_per', 'sum'))
    cob_reg['cob_%'] = cob_reg.com / cob_reg.projetos * 100
    fam = df.groupby('regiao').apply(lambda x: x.loc[x.tem_per == 1, 'assent'].sum() / x.assent.sum() * 100)
    cob_reg['cob_fam_%'] = fam
    cob_fase = df.groupby('fase').agg(projetos=('cod', 'size'), com=('tem_per', 'sum'))
    cob_fase['cob_%'] = cob_fase.com / cob_fase.projetos * 100
    cob_forma = df.groupby('forma').agg(projetos=('cod', 'size'), com=('tem_per', 'sum'))
    cob_forma['cob_%'] = cob_forma.com / cob_forma.projetos * 100
    cob_dec = df.groupby((df.ano // 10) * 10).agg(projetos=('cod', 'size'), com=('tem_per', 'sum'))
    cob_dec['cob_%'] = cob_dec.com / cob_dec.projetos * 100
    for k, t in [('regiao', cob_reg), ('fase', cob_fase), ('forma', cob_forma), ('decada', cob_dec)]:
        t.to_csv(f'{out}/cob_{k}_{nome}.csv')
    resumo[nome] = dict(projetos=len(df), com=int(df.tem_per.sum()), cob=df.tem_per.mean() * 100,
                        cob_fam=df.loc[df.tem_per == 1, 'assent'].sum() / df.assent.sum() * 100,
                        n_deseq=int(b.deseq.sum()), n_niveis=len(b), logit=meta)
resumo['codigos_fora_da_relacao'] = sorted(extra)[:50]
resumo['n_codigos_fora'] = len(extra)
json.dump(resumo, open(f'{out}/resumo.json', 'w'), ensure_ascii=False, indent=1, default=str)
print(json.dumps(resumo, ensure_ascii=False, indent=1, default=str))
