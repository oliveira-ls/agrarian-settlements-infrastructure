"""F3, passo 0: extrai do Censo 2022 (agregados por setor) as variáveis do Quadro 1.
Uso: python3 -I f3_00_extrai_censo.py <caracteristicas_domicilio2_BR.zip> <basico_BR.zip> <work_dir>
"""
import sys, zipfile
import pandas as pd
d2, bas, out = sys.argv[1:4]
cols = ['setor'] + [f'V{n:05d}' for n in list(range(111,119)) + [199,200,201] + list(range(232,239)) + list(range(309,317)) + list(range(397,403)) + [463,464]]
z = zipfile.ZipFile(d2)
pd.read_csv(z.open(z.namelist()[0]), sep=';', usecols=cols, dtype=str, encoding='latin1').to_parquet(f'{out}/dom2.parquet', index=False)
z = zipfile.ZipFile(bas)
pd.read_csv(z.open(z.namelist()[0]), sep=';', dtype=str, encoding='latin1',
            usecols=['CD_SETOR','SITUACAO','CD_SIT','CD_TIPO','CD_REGIAO','CD_UF','CD_MUN','CD_RGI','v0001','v0002','v0003','v0007']
            ).to_parquet(f'{out}/basico.parquet', index=False)
