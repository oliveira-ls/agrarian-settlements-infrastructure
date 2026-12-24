# Correspondência dos universos do Artigo 2 e do Artigo 3

10/11/2026, refeita em 23/11/2026 · Rafael Venturini Trindade

`correspondencia_universos_A2_A3.csv` tem uma linha por projeto que está em pelo menos um destes universos: o do Artigo 2 no v0.4, o do Artigo 2 no v0.5 e o do Artigo 3. São 7.688 projetos ao todo.

## Os três universos

| Universo | Regra | Projetos |
|---|---|---|
| Artigo 3 | Lista do protocolo 2.1, seção 4, portão 1 (`estados_por_projeto.json`, commit 606b6bd) | 7.134 |
| **Artigo 2, v0.5 (vigente desde 10/11)** | **A lista do Artigo 3 com criação até 31/07/2022** | **7.132** |
| Artigo 2, v0.4 (até 09/11) | Formas Desapropriação, Arrecadação, Compra e Venda, Cessão, Doação e em branco, com criação até 31/07/2022 | 7.139, dos quais 6.846 com perímetro |

**No v0.5, os dois artigos usam o mesmo universo, a menos de 2 projetos**: os criados depois de 31/07/2022, que o Artigo 2 tira porque compara com o Censo 2022. São o AL0214000 (PA Vila São Pedro, Viçosa, AL, criado em 22/09/2025, 37 domicílios no Artigo 3) e o MA0511000 (PA Santa Isabel, Itinga do Maranhão, MA, criado em 13/09/2022, 90 domicílios no Artigo 3). A coluna `universo_A2_v05` marca os 7.132.

## Da passagem do v0.4 para o v0.5

As colunas `situacao` e `motivo` comparam o universo do v0.4 com o do Artigo 3. Elas mostram o que o v0.5 mudou:

| Situação | Projetos | Motivo | No v0.5 |
|---|---|---|---|
| Nos dois | 6.585 | — | Ficam |
| Só no v0.4, sem perímetro | 293 | Entram só na análise de cobertura (8.1) | Continuam só na cobertura |
| Só no Artigo 3 | 280 | Forma "Em Obtenção – T.Coop.Tec. SPU", fora do v0.4 | Entram |
| Só no Artigo 3 | 267 | Outras formas (Transferência, Discriminação, Adjudicação, Reversão de Domínio, Confisco e outras), [decidir] no v0.4 | Entram |
| Só no v0.4 | 259 | Menos de 10 domicílios no Artigo 3. O v0.5 leva o piso de 10 domicílios para o universo | Saem |
| Só no Artigo 3 | 2 | Criados depois de 31/07/2022 | Continuam fora do Artigo 2 |
| Só no v0.4 | 2 | MG0229000 e MS0044000: têm perímetro e 10 ou mais domicílios no recorte do Artigo 3, mas não estão na lista | Saem. Pergunta para o Pedro: por que o Artigo 3 os deixou fora |

## Fontes

- **Universo do Artigo 3:** campo `unidades` de `data/processed/artigo_03/insumos/estados_por_projeto.json`.
- **Atributos do projeto:** `insumos/sipra_projetos.csv`, com a relação do SIPRA de 06/03/2026.
- **Perímetro público:** `insumos/uf_geografica.csv`, com 8.096 perímetros.
- **`conjunto_a3` e domicílios do Artigo 3:** `insumos/recorte_por_assentamento.csv`.
- **Endereços do CNEFE no Artigo 2:** `matriz_indicadores_A3.csv`, desta pasta. Desde 10/11, essa coluna inclui os endereços com setor fora da malha de 2022, realocados pelo ponto (ver o README da pasta). Desde 23/11, cada setor de várias partes da malha conta uma vez. Com o recorte do Artigo 3 de 12/11 (commit 764a119), ela bate com os domicílios do Artigo 3 em 7.096 dos 7.132 projetos do universo do v0.5 (99,5%).

## Colunas

- `prefixo`: a sigla do tipo de projeto (PA, PAR, PE...), como no arquivo do Artigo 3. Não é a UF.
- `grupo_forma_v04`: o grupo da forma de obtenção pela seção 2 do v0.4.
- `universo_A2_v04`, `universo_A2_v05`, `universo_A3_7134`: se o projeto está em cada universo.
- `domicilios_A3`: a coluna `dom` do recorte do Artigo 3.
- `enderecos_cnefe_A2`: os endereços de domicílio particular do CNEFE dentro do perímetro, no Artigo 2. Fica vazia fora do universo do Artigo 2 no v0.5.
- `situacao`: `ambos`, `so_A2`, `so_A2_sem_perimetro` ou `so_A3`, na comparação do v0.4 com o Artigo 3.

## Como reproduzir

```
python3 -I scripts/f3_06_correspondencia_universos.py data/processed/artigo_03/insumos matriz_indicadores_A3.csv correspondencia_universos_A2_A3.csv
```

Os insumos do Artigo 3 usados em 23/11/2026 têm estes SHA-256. O recorte é o de 12/11 (commit 764a119). A lista de projetos é a cópia de 06/11: a versão atual (`950ada5b…`) muda só a UF e o rótulo da fase 07, que este script não lê (CHANGELOG):

| Arquivo | SHA-256 |
|---|---|
| `sipra_projetos.csv` | `d1c6d9481d0031852dc6da6ba8bbbdd0b617e0d9e1a31c0bfda81068b26025de` |
| `uf_geografica.csv` | `332640cae0a3196ea0dcced9a1e8d885a9bc05ae2201bd7536232d9cc5d7a6c4` |
| `recorte_por_assentamento.csv` | `f161521db4d4a8abf327955e1968fb1556b1109ea0a8b3aeb779b97097f19bf1` |
| `estados_por_projeto.json` | `92c8951bbc125a406d4fd5e6c79d92f2a8c895c8fb1336189974dc47f196e882` |

Se o Artigo 3 refizer os insumos, basta rodar o script de novo.
