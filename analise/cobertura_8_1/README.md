# A2-F3 | Análise de cobertura dos perímetros (seção 8.1 do protocolo A2-F2 v0.2.2)

Esta pasta compara os projetos da relação do SIPRA (Relatório 0227, 06/03/2026) com e sem perímetro público na camada do INCRA, conforme a seção 8.1 do protocolo. Ela não usa nenhuma variável de carência. O teste das agrovilas, que é a segunda parte da 8.1, fica com o Pedro.

## Entradas

| Base | Onde está | sha256 |
| --- | --- | --- |
| Relação de projetos do SIPRA, CSV do gov.br, 06/03/2026 (latin-1, separador `;`) | https://www.gov.br/incra/pt-br/assuntos/reforma-agraria/assentamentos-relacao-de-projetos | `ade16919f04918c1b0e1232afc56563a0df7ccda64b001191b3f5b87c176507b` |
| Perímetros dos projetos, 8.215 polígonos | v0.1-dados, `data/raw/incra_perimetros/Assentamento_Brasil.parquet` | `1952bc77852cc309e30dd6fe389eeec2b9b45189a707703ab7220daaeab0cb29` |

## Como rodar

Na pasta `cobertura_8_1/`:

```bash
python3 -I cobertura.py <relacao.csv> <Assentamento_Brasil.parquet> .
```

O script lê só a coluna `cd_sipra` da camada de perímetros. Ele foi rodado com Python 3.13, pandas 3.0.5, numpy 2.5.3, statsmodels 0.15.0 e pyarrow 26.0.1.

## Regras aplicadas

As regras seguem o protocolo v0.2.2:

- **Famílias:** vale a ordem do PDF, em que a coluna 5 é a de assentadas e a coluna 6, a de capacidade.
- **Áreas impossíveis:** SP0406000 e SE0046000 ficam fora das estatísticas de área.
- **Região:** definida pela Superintendência.
- **UF:** os prefixos de código MB, SM e AT (SR 27 e 30) contam como PA. O prefixo MF (SR 29) vira a categoria "MSF (BA/PE)".
- **Universo principal:** forma de obtenção Desapropriação, Arrecadação, Compra e Venda, Cessão, Doação ou em branco, e criação até 31/07/2022. São 7.139 projetos. As "outras formas" ficam fora enquanto a decisão estiver pendente (seção 12).
- **Desequilíbrio:** diferença padronizada com |d| > 0,1.
- **Logística descritiva de "tem perímetro":** as categorias de referência são NE, fase 05 e Desapropriação, e níveis com menos de 20 projetos não entram.

## Saídas

Cada arquivo sai em duas versões: `_todos` (relação inteira) e `_principal` (universo principal).

| Arquivo | Conteúdo |
| --- | --- |
| `resumo.json` | Cobertura em projetos e em famílias, número de desequilíbrios, ajuste da logística e códigos da camada que não estão na relação |
| `balanco_*.csv` | Média ou proporção com e sem perímetro e diferença padronizada, por variável e nível |
| `logit_*.csv` | Coeficientes, razões de chance, valores-p e intervalos de 95% |
| `cob_regiao_*.csv`, `cob_fase_*.csv`, `cob_forma_*.csv`, `cob_decada_*.csv` | Cobertura por grupo |

## Resultado principal (06/11/2026)

**Cobertura:**

- no universo principal: 95,9% dos projetos (6.846 de 7.139) e 93,0% das famílias assentadas;
- na relação inteira: 81,2%.

A falta de perímetro se concentra em três grupos: Reconhecimento (38,0% de cobertura), forma em branco (1,8%) e projetos criados na década de 2020 (2,6%).

**Projetos sem perímetro no universo principal:** são 293, com 50.081 famílias. Em relação aos que têm perímetro, eles:

- são maiores, com capacidade média de 386 famílias contra 111;
- estão mais no Norte, no Centro-Oeste e no Sudeste;
- vêm mais de Arrecadação e de Compra e Venda;
- estão mais na fase 03.

Na logística, o ano de criação perde efeito (OR de 0,87 por década, p = 0,21).

**Hipótese da 8.1:** foi sustentada em parte. Faltam também projetos da fase 07, cuja leitura depende da legenda, ainda pendente.

**Camada sem correspondência na relação:** seis códigos da camada não estão na relação de 06/03/2026. São BA0966000, BA0968000, BA0983000, MA0437000, MA1044000 e MG0220000.

A leitura desses números para os limites do artigo está na seção 11 do protocolo v0.2.2.
