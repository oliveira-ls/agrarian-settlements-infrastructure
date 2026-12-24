"""F3, passo 13 (16/12/2026): monta sensibilidades_entorno_aneis_urbano.csv a partir das rodadas dos passos 4 e 5
com o entorno trocado, como descrito no README (anéis de 2, 5 e 10 km e "sem setores a até 5 km de área urbana").

O arquivo saiu em 23/11/2026 de rodadas feitas à mão sobre cópias da work. Este script refaz essas rodadas e grava
o mesmo arquivo, para que ele possa ser reproduzido a partir da main.

Requer, na work principal, as saídas dos passos 0 a 4 e as do passo 10 (aneis_2km.parquet, aneis_5km.parquet,
aneis_10km.parquet e setores_urbanos_5km.parquet).

Para cada variante, copia a work, troca a entrada e roda os passos 4 e 5 na cópia:
- anel de d km: aneis_{d}km.parquet no lugar de fronteira.parquet; a linha entorno_fronteira do passo 5 vira anel_{d}km;
- proximidade urbana: setores_urbanos_5km.parquet gravado como setores_fora_do_entorno.parquet; as linhas principal,
  entorno_mun, entorno_fronteira, entorno_puro e entorno_rgi do passo 5 viram sem_setores_a_5km_de_area_urbana e
  sem_area_urbana_5km+entorno_{mun, fronteira, puro, rgi}.

Uso: python3 -I f3_13_sensibilidades_aneis_urbano.py <work_principal> <pasta dos scripts> <saida> <data da rodada, AAAA-MM-DD>
As cópias ficam em <work_principal>_anel{d} e <work_principal>_urbano e podem ser apagadas depois.
"""
import sys, os, shutil, subprocess
import pandas as pd

work, sdir, sai, data = sys.argv[1:5]
ENTRADAS = ['relacao.parquet', 'setores.parquet', 'ps.parquet', 'setor_N.parquet', 'fronteira.parquet',
            'carencia_setor.parquet', 'perimetros.parquet', 'basico.parquet', 'dom2.parquet']


def roda(nome, prepara):
    w = f'{work}_{nome}'
    s = f'{w}/saida'
    shutil.rmtree(w, ignore_errors=True)
    os.makedirs(s)
    for f in ENTRADAS:
        if os.path.exists(f'{work}/{f}'):
            shutil.copy2(f'{work}/{f}', f'{w}/{f}')
    prepara(w)
    for passo, args in [('f3_04_projeto_entorno.py', [w]), ('f3_05_testes.py', [w, s, data])]:
        subprocess.run([sys.executable, '-I', f'{sdir}/{passo}', *args], check=True)
    return pd.read_csv(f'{s}/sensibilidades_h2.csv', dtype=str)   # texto, para gravar os números como o passo 5


linhas = []
for d in [2, 5, 10]:
    def anel(w, d=d):
        shutil.copy2(f'{work}/aneis_{d}km.parquet', f'{w}/fronteira.parquet')
    t = roda(f'anel{d}', anel)
    linhas.append(t[t.sensibilidade == 'entorno_fronteira'].assign(sensibilidade=f'anel_{d}km'))


def urbano(w):
    shutil.copy2(f'{work}/setores_urbanos_5km.parquet', f'{w}/setores_fora_do_entorno.parquet')


t = roda('urbano', urbano)
nomes = {'principal': 'sem_setores_a_5km_de_area_urbana',
         'entorno_mun': 'sem_area_urbana_5km+entorno_mun',
         'entorno_fronteira': 'sem_area_urbana_5km+entorno_fronteira',
         'entorno_puro': 'sem_area_urbana_5km+entorno_puro',
         'entorno_rgi': 'sem_area_urbana_5km+entorno_rgi'}
for orig, novo in nomes.items():
    linhas.append(t[t.sensibilidade == orig].assign(sensibilidade=novo))

pd.concat(linhas).to_csv(f'{sai}/sensibilidades_entorno_aneis_urbano.csv', index=False)
print('gravado:', f'{sai}/sensibilidades_entorno_aneis_urbano.csv')
