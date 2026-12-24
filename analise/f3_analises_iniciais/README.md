# A2-F3 · Análises iniciais (protocolo v0.5.5)

09/11/2026, refeita em 10/11/2026 (universo do v0.5), em 17/11/2026 (entorno escolhido), em 21/11/2026 (malha da equipe) e em 23/11/2026 (setores de várias partes e perímetros); acesso em 24/11/2026; amostra constante e limites da contaminação em 29/11/2026; zeros da vizinhança imediata e gerador das sensibilidades de anéis e proximidade urbana em 16/12/2026 · Rafael Venturini Trindade

Esta pasta fecha as análises da F3 que faltavam depois da 8.1:

- a passagem do setor ao projeto (seção 3), com o tratamento do sigilo;
- a pureza (seção 5) e o entorno (seção 4);
- o diferencial e a classificação (seção 7);
- a H1 (8.2), a H2 (8.3), o Quadro 2 e os perfis (seção 9);
- as sensibilidades (seção 10);
- duas tabelas descritivas: agrovilas fora de perímetro (8.1) e fase por idade (8.5).

Também saem a **matriz de indicadores para o Artigo 3** e a **tabela de correspondência dos universos** dos dois artigos.

## Acrescentado em 16/12: zeros da vizinhança imediata e reprodução dos anéis e da proximidade urbana

Responde ao parecer do Pedro sobre a versão RESR do Artigo 2 (15/12). A F3 foi refeita do passo 0 ao 5 com os insumos de `fontes_sha256.txt`, todos conferidos (IBGE baixado de novo do FTP e do geoftp; INCRA e Artigo 3 das cópias locais), com as versões de Python e das bibliotecas listadas em "Como reproduzir". `h2_principal.csv`, `sensibilidades_h2.csv`, `h1_projetos.csv` e `diferencial_projeto.csv` saíram idênticos byte a byte aos desta pasta.

1. **Zeros da vizinhança imediata** (`f3_12b_zeros_vizinhanca.py`, `zeros_vizinhanca_imediata.csv`). As medianas de D na fronteira direta são zeros exatos, e não arredondamento. Todos os diferenciais nulos vêm de projetos com carência nula ou total dos dois lados:

| Item | Projetos | D < 0 | D = 0 | D > 0 | Zeros com carência nula dos dois lados | Zeros com carência total dos dois lados |
|---|---|---|---|---|---|---|
| Água | 2.778 | 46,6% | 9,7% | 43,7% | 263 | 7 |
| Esgoto | 2.789 | 44,5% | 9,8% | 45,8% | 0 | 273 |
| Lixo | 2.783 | 42,6% | 8,4% | 49,0% | 1 | 233 |

2. **Mediana nula sem sinal** (protocolo v0.5.5, desvio de 16/12, seção 13). O critério da instabilidade do Quadro 2 não dizia como tratar a mediana nula. Fica fixado que o zero não tem sinal. Com essa regra, nenhum item troca de sinal entre as versões de entorno; com o zero como sinal próprio, a instabilidade ocorreria na água, no esgoto e no lixo. No anel de 2 km, a mediana do esgoto é +0,05, e não zero.
3. **Anéis e proximidade urbana reproduzíveis** (`f3_13_sensibilidades_aneis_urbano.py`). `sensibilidades_entorno_aneis_urbano.csv` tinha saído em 23/11 de rodadas feitas à mão sobre cópias da work. O script refaz essas rodadas (passos 4 e 5 com o entorno trocado) e grava o arquivo idêntico byte a byte ao desta pasta (SHA-256 `b575bfd7f92c7ce6…`).

## Acrescentado em 29/11: amostra constante e limites da contaminação

**Amostra constante entre escalas e limites da contaminação** (`f3_12_amostra_constante_limites.py`, rodada de 29/11/2026). Responde à revisão do Artigo 2 para a RESR. A F3 foi refeita do zero com os insumos de `fontes_sha256.txt` (todos conferidos): os passos 0 a 5 reproduziram byte a byte as 13 saídas desta pasta, e os anéis (f3_10 e passo 4 com `aneis_{d}km.parquet` no lugar de `fronteira.parquet`) reproduziram os n e as medianas da tabela dos anéis.

1. **Amostra constante** (`amostra_constante_escalas.csv`): mediana de D em cada escala, só nos projetos com D definido em todas elas (2.730 na água, 2.746 no esgoto, 2.711 no lixo). IC 95% por município, 500 repetições.

| Entorno | Água | Esgoto | Lixo |
|---|---|---|---|
| Fronteira direta (100 m) | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,3) |
| Anel de 2 km | 0,0 (−0,1 a 0,0) | 0,2 (0,0 a 0,5) | 1,1 (0,7 a 1,5) |
| Anel de 5 km | −0,3 (−0,4 a −0,1) | 1,3 (0,9 a 1,7) | 2,7 (2,1 a 3,4) |
| Anel de 10 km | −0,4 (−0,5 a −0,2) | 3,7 (2,9 a 4,8) | 5,7 (4,6 a 6,6) |
| Município por forma (principal) | −0,2 (−0,4 a −0,1) | 4,2 (3,2 a 5,2) | 7,3 (6,4 a 8,4) |

O gradiente se mantém com os mesmos projetos; não vem da composição das escalas.

2. **Comparação pareada** (`amostra_constante_pareado.csv`): distribuição de D por escala, partes com D < 0, = 0 e > 0, diferença pareada contra o entorno principal e trocas de sinal e de classe. Entre a fronteira direta e o principal, a diferença pareada mediana é −5,7 no lixo, −2,6 no esgoto e 0,0 na água; mudam de classe 45% dos projetos no lixo, 37% no esgoto e 25% na água.
3. **Limites da contaminação** (`limites_contaminacao.csv`): sem supor a carência dos vizinhos misturados no setor, a carência do projeto fica entre max(0, (p − c)/(1 − c)) e min(1, p/(1 − c)), com c = 1 − pureza (Horowitz e Manski, 1995). Mediana dos limites de D no entorno principal:

| Item | Todos os projetos | Pureza ≥ 0,75 |
|---|---|---|
| Água | −3,5 a 3,6 | −1,8 a −0,2 |
| Esgoto | 0,0 a 10,3 | 2,9 a 7,1 |
| Lixo | 0,4 a 13,4 | 7,5 a 11,0 |

Os projetos com pureza ≥ 0,75 são 1.809 dos 7.132 do universo (25%) e somam 49,3% das famílias. Comandos em "Como reproduzir".

## Acrescentado em 24/11: acesso

**Acesso** (`f3_08_acesso.py`, seção 6). Carência: endereço de domicílio particular do CNEFE a mais de 5 km da via mais próxima; sensibilidades de 2 e 10 km, com `highway=track` e distância contínua. Vias: SNV do DNIT (sem trechos planejados, travessias e obras de implantação) e OpenStreetMap de 23/11/2026.

O OSM veio em 21 recortes de download.openstreetmap.fr (Norte inteiro e as outras 20 UFs uma a uma), porque o arquivo nacional não passava inteiro pela transferência. Os arquivos foram conferidos pelo MD5 do servidor (`osm_md5.txt`). `osm_extrai_vias.py` tira de cada recorte as vias das classes usadas. O passo 8 lê, para cada UF do CNEFE, só as vias na caixa da UF ampliada em 50 km, que é a distância máxima medida. Uma via que aparece em dois recortes conta uma vez. O resultado é o mesmo de ler o país inteiro, com menos memória: numa amostra de 7.500 endereços de cinco UFs (DF, TO, SE, MT e SP), a distância calculada assim é idêntica à da força bruta sobre todas as vias de todos os recortes, nas duas versões da malha. O número de endereços por projeto é igual ao do passo 2 nos 7.132 projetos, e as contagens por UF batem com as do teste só com SNV nos dez estados que ele processou.

| Indicador | n | Mediana p | Mediana e | Mediana de D | IC 95% | Pior | Igual | Melhor |
|---|---|---|---|---|---|---|---|---|
| Acesso, 5 km (principal) | 7.132 | 0,0 | 0,0 | 0,0 | 0,0 a 0,0 | 315 | 6.536 | 281 |
| Acesso, 2 km | 7.132 | 0,0 | 1,4 | −0,2 | −0,3 a −0,1 | 777 | 5.523 | 832 |
| Acesso, 10 km | 7.132 | 0,0 | 0,0 | 0,0 | 0,0 a 0,0 | 161 | 6.756 | 215 |
| Acesso, 5 km, com track | 7.132 | 0,0 | 0,0 | 0,0 | 0,0 a 0,0 | 275 | 6.604 | 253 |
| Distância média (km) | 7.132 | 0,11 | 0,20 | −0,04 | −0,04 a −0,03 | | | |

Em 6.532 projetos (92%), nenhum endereço fica a mais de 5 km de uma via. Por região, todas as medianas ficam dentro da margem; no limiar de 2 km, as maiores são a favor do assentamento, no Norte (−1,7) e no Centro-Oeste (−3,9). Endereços: 1.191.807 nos 7.132 projetos do universo (1.308.373 em todos os perímetros) e 10.261.844 nos setores elegíveis do entorno. O acesso só foi calculado com o entorno principal.

**Com o acesso, o Quadro 2 dá continuidade plena nos quatro itens** (`acesso_resumo.json`): água −0,3, esgoto 3,4, lixo 6,4 e acesso 0,0. A H2 não se sustenta nos dois itens do INCRA. **No acesso, a leitura é provisória.** O protocolo não fixava a fonte nem as classes de via, e as escolhas abaixo estão registradas como desvio datado no v0.5.4, à espera da validação do Pedro e do Lucas. Além disso, a medida quase não discrimina: a mediana de p e a de e são 0,0. Um D igual a zero aqui mostra mais o limite da medida do que continuidade.

**Limite.** A medida quase não tem carência dos dois lados. A distância a uma via mapeada não diz se a estrada passa na chuva, e a cobertura do OSM no rural é desigual. Escolhas a conferir com o Pedro e o Lucas:

- SNV sem os trechos planejados, as travessias e as obras de implantação;
- OSM com highway de motorway a tertiary (e os _link), unclassified, residential e living_street, e sensibilidade com track;
- distância do ponto do endereço à via mais próxima, em qualquer UF;
- entorno pela mesma regra principal, com endereços no lugar dos domicílios do Censo.

## Acrescentado em 23/11 (noite): sensibilidades, descritivas e diagnóstico

Sobre a rodada corrigida de 23/11, sem mudar nenhuma saída da regra principal (conferido byte a byte depois de cada passo novo).

**Anéis de 2, 5 e 10 km** (`f3_10_aneis_urbano.py` e passos 4 e 5 com o anel no lugar da fronteira direta). Setores rurais de tipo 0 a até d km do perímetro original (distância entre polígonos, EPSG 5880), com as mesmas regras mínimas da fronteira (sem endereço em perímetro, domicílio do CNEFE, piso de 30 domicílios com dado). Mediana de D (IC 95% por município, 500 repetições):

| Entorno | Projetos (água) | Água | Esgoto | Lixo |
|---|---|---|---|---|
| Fronteira direta (100 m) | 2.778 | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,4) |
| Anel de 2 km | 4.417 | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,3) | 0,8 (0,5 a 1,3) |
| Anel de 5 km | 5.577 | 0,0 (−0,1 a 0,0) | 0,9 (0,6 a 1,3) | 2,5 (1,9 a 3,3) |
| Anel de 10 km | 6.276 | −0,2 (−0,3 a −0,1) | 2,9 (2,2 a 3,7) | 5,7 (4,6 a 6,7) |
| Município por forma (principal) | 6.719 | −0,3 (−0,4 a −0,2) | 3,4 (2,7 a 4,4) | 6,4 (5,5 a 7,4) |

O diferencial cresce com a distância do entorno, sem trocar de sinal e sem passar da margem.

**Sem setores a menos de 5 km de área urbana.** Sai de todas as versões de entorno o setor rural de tipo 0 a até 5 km de algum setor urbano (CD_SIT 1 a 3) da malha, em qualquer UF: 69.183 dos 94.133 setores rurais de tipo 0. O passo 4 lê a lista em `setores_fora_do_entorno.parquet`, que só existe na work dessa sensibilidade. Regra principal sem esses setores: água −0,2 (−0,5 a 0,0), esgoto 1,2 (0,8 a 1,7) e lixo 0,9 (0,6 a 1,2), com 6.544 a 6.552 projetos. Tirar o entorno perto da cidade reduz o diferencial: a proximidade urbana deixa o entorno com menos carência e puxa D para cima. O Quadro 2 continua em continuidade plena. Nas outras versões de entorno sem esses setores, o lixo fica em 9,4 no município sem forma, 12,6 no entorno puro e 19,2 na região imediata (`sensibilidades_entorno_aneis_urbano.csv`).

**Perfis por grande região** (`perfis_por_regiao.csv`, seção 9). No lixo, o passivo do assentamento (carência alta e pior que o entorno) vai de 31,9% dos projetos no Norte a 59,8% no Sul; no Norte, o perfil dominante é a carência rural compartilhada (58,7%). Na água, o passivo é de 16,7% no Nordeste e 13,2% no Norte, e fica abaixo de 4% no Centro-Sul.

**Indicadores de apoio de água** (`apoio_agua.csv`, seção 6), assentamento contra entorno principal, descritivos. A chuva como forma principal quase não separa os dois lados: no Nordeste, média de 6,0% dos domicílios no assentamento e 5,4% no entorno (mediana de D −0,1). A classe C (domicílio sem ligação à rede) tem mediana de 89,3% no assentamento e 79,2% no entorno (D mediano 2,0); a classe B (ligado à rede, usa outra fonte), 1,8% e 4,5%.

**Por Superintendência** (`perfis_por_superintendencia.csv`, sem ordenar projetos). Na água, o afastamento do entorno aparece no Médio São Francisco (SR 29: mediana de D 6,0; 43% dos projetos com carência alta e piores que o entorno) e no Pará (SR 01: 7,0 e 43%). No Pará, ele vem todo dos projetos da forma "Em Obtenção – T.Coop.Tec. SPU": mediana de 18,7 nos 232 projetos SPU com classe, contra −1,8 nos outros 101. No lixo, a mediana passa da margem em Santa Catarina (24,4), no Paraná (17,6), no Rio de Janeiro (14,8), no Rio Grande do Sul (14,1) e no Distrito Federal e Entorno (13,1).

**Idade e fase** (`diferencial_por_idade_fase.csv`, seção 8.5, descritivo). Na água, a mediana de D passa de 0,5 nos projetos de 5 a 10 anos a −0,4 nos de 15 anos ou mais; no lixo, de 3,5 nos de 10 a 15 anos a 7,7 nos de 25 anos ou mais. Entre os projetos com 15 anos ou mais, os 509 da fase 07 ficam em −0,2 (água), 2,8 (esgoto) e 8,2 (lixo), contra −0,5, 3,4 e 6,9 nas outras fases.

**I de Moran do diferencial** (`f3_11_moran.py`, `moran_diferencial.csv`; diagnóstico fora dos testes, seção 8.4). Cinco vizinhos pelos centroides dos perímetros, 999 permutações. Há dependência espacial positiva em todos os itens (água 0,39; esgoto 0,22; lixo 0,31; p = 0,001). Com um projeto por componente conexa, o I cai para 0,23, 0,08 e 0,15 e continua significativo. Por isso os intervalos são por município e por componente, e não por projeto.

## O que mudou em 23/11

A conferência da fronteira direta com o Artigo 3 (#11, 21 a 23/11) achou dois problemas nos scripts. Antes de corrigir, a rodada de 21/11 foi refeita do passo 0 ao 7 com os scripts da main e os mesmos insumos (todos conferidos pelo SHA-256 de `fontes_sha256.txt`), e as saídas ficaram idênticas byte a byte às da main. Assim, toda a diferença abaixo vem das correções.

**1. Setores de várias partes contados uma vez** (`f3_04`, `f3_05`). A malha de 2022 guarda 914 setores em mais de uma feição: 472.780 linhas para 468.099 setores, com 2 a 247 partes por setor e atributos iguais entre as partes. O passo 2 grava `setores.parquet` com uma linha por feição, e o passo 4 juntava a carência do setor a esse arquivo sem tirar as repetições. A carência desses setores entrava repetida uma vez por parte no projeto e no entorno. No universo, 183 projetos tinham `n_end` inflado; no PA0583000, 2.995 endereços contra 653. É o mesmo erro que o Artigo 3 corrigiu no PR #104. Nenhum setor de agrovila tem mais de uma parte, e a tabela de agrovilas não muda.

**2. Todos os perímetros na condição "sem endereço em perímetro"** (`f3_01`). O passo 1 gravava só os perímetros de projetos da relação do SIPRA que estão em algum universo: 8.090 dos 8.096. Ficavam de fora os 6 perímetros sem projeto no SIPRA (BA0966000, BA0968000, BA0983000, MA0437000, MA1044000 e MG0220000). Agora entram todos. É o caso do BA0980000: 20 dos 264 domicílios do setor 292420705000008 estão no perímetro do BA0983000.

**3. Fronteira direta só com setor que tem domicílio do CNEFE** (`dom_setor > 0`, `f3_04` e `f3_07`), regra do Artigo 3 adotada na #11 em 23/11. Com o piso de 30 domicílios com dado, quase não muda nada.

**4. Componentes do bootstrap só com projetos da relação** (`f3_05`), para que os 6 perímetros novos não liguem componentes. Continuam 3.740 componentes no universo.

**5. Recorte do Artigo 3 de 12/11** (commit 764a119) na correspondência dos universos (`f3_06`) e no diagnóstico da regra do endereço (`f3_07`). A cópia de 06/11 (606b6bd) tinha o mesmo erro dos setores de várias partes.

**Efeito na regra principal** (mediana de D, IC 95% por município):

| Item | 21/11 | 23/11 | Só a correção 1 |
|---|---|---|---|
| Água | −0,4 (−0,5 a −0,2) | −0,3 (−0,4 a −0,2) | −0,3 |
| Esgoto | 3,2 (2,6 a 4,2) | 3,4 (2,7 a 4,4) | 3,4 |
| Lixo | 6,4 (5,6 a 7,4) | 6,4 (5,5 a 7,4) | 6,4 |

A correção 1 responde por quase toda a mudança; a 2 mexe na segunda casa decimal da água. **A leitura não muda:** H2 não se sustenta, o Quadro 2 segue em continuidade plena nos três itens testados, sem desvantagem geral e sem troca de sinal, e a H1 se sustenta. Nas versões de entorno, o lixo vai de 0 na fronteira direta a 18,6 na região imediata (antes, 17,7).

Os números das seções abaixo são os da rodada de 23/11. A rodada de 21/11 continua no histórico do repositório (commit 3385a29).

## O que mudou em 21/11

**1. A malha de setores passou a ser a da equipe.** Os passos 2 a 6 rodaram de novo com a malha `BR_setores_CD2022.gpkg` registrada no `MANIFESTO` da v0.1-dados (SHA-256 `7709750446c5fa2333afa460256c2b0dc0b73bcc3f5226b9650300d02f1db265`), fixada para a equipe na #11 em 18/11. Até 17/11 a F3 usava a malha com atributos do FTP do IBGE (`7b961b05…`).

- As duas malhas têm as mesmas 472.780 feições e os mesmos 468.099 setores, com geometria igual em todos.
- CD_SIT, CD_TIPO e CD_RGI são iguais em todos os setores reais. Só diferem 2 pseudo-setores de lagoa do RS (430000100000000 e 430000200000000), que na malha da equipe têm esses campos vazios.
- Os outros campos vazios vêm como "." numa malha e nulos na outra. A ordem das feições muda, e a malha antiga tem as colunas v0001 a v0007 a mais.

**Os resultados não mudam.** Todas as saídas ficaram idênticas byte a byte às de 17/11, exceto o campo `data` do `resumo.json`.

**2. Duas correções nos scripts, sem efeito nos números.**

- `f3_04` e `f3_05`: os campos vazios dos 2 pseudo-setores de lagoa passam a valer 0 (`fillna('0')`) antes da conversão para inteiro. Sem isso, os scripts paravam com erro na malha da equipe.
- `f3_05`: a data do `resumo.json` deixou de ser fixa no código ("2026-11-17"). Agora é a data da rodada, passada como 3º argumento ou na variável `F3_DATA_RODADA`. O script não lê o relógio, para que a mesma rodada dê o mesmo `resumo.json` byte a byte.

**3. Nova sensibilidade: regra do endereço pela coordenada** (`scripts/f3_07_regra_endereco.py`, pasta `regra_endereco/`). Ver em "Outras sensibilidades", abaixo.

## O que mudou em 17/11

**O entorno deixa de ser provisório.** Pela decisão de 17/11 (proposta do Pedro, desvio datado no protocolo v0.5.1), o entorno principal é o **rural do município, ponderado pela forma de ocupação do projeto**:

E(j) = a(j) · E_A(j) + [1 − a(j)] · E_D(j)

- **a(j):** fração dos endereços do projeto fora de setor CD_SIT 8, o que inclui agrovila e setor urbano (decisão do Rafael para o v0.5.1).
- **E_A:** carência no aglomerado rural do município (CD_SIT 5 a 7).
- **E_D:** carência no rural disperso do município (CD_SIT 8).

Valem as regras mínimas da seção 4: CD_SIT 5 a 8, CD_TIPO 0, sem endereço em perímetro. Abaixo de 30 domicílios com dado no município, vale a Região Geográfica Imediata na mesma forma. Os limites do sigilo (lo e hi) seguem a mesma conta.

O entorno municipal das rodadas anteriores (`entorno_mun`), a fronteira direta, o entorno puro e a região imediata passam a sensibilidade. A exclusão dos setores a menos de 5 km de área urbana fica para a próxima rodada, porque precisa da distância de cada setor à área urbana.

A escolha veio depois de vistos os resultados de 09 e 10/11 e segue a cobertura: pela fronteira direta, a maior parte dos projetos fica sem entorno. Todas as versões estão em `sensibilidades_h2.csv`.

Mudam `h2_principal.csv`, `h2_por_regiao.csv`, `sensibilidades_h2.csv`, `perfis.csv`, `diferencial_projeto.csv`, `matriz_indicadores_A3.csv` e `resumo.json`. A H1, as tabelas descritivas e a correspondência dos universos não dependem do entorno e ficam idênticas às de f6964b8.

## O que mudou em 10/11

1. **Universo do v0.5.** O universo principal passou a ser o do protocolo v0.5: a lista dos 7.134 projetos do Artigo 3 (`data/processed/artigo_03/insumos/estados_por_projeto.json`), com criação até 31/07/2022. São **7.132 projetos**, todos com perímetro e com endereço do CNEFE. O universo do v0.4 (6.846 projetos com perímetro) ficou como sensibilidade.
2. **Correção na atribuição dos endereços.** 7,9% dos endereços de domicílio do CNEFE trazem código de setor que não existe na malha de setores de 2022. Na rodada de 09/11, o passo 2 descartava esses endereços, e 527 projetos ficaram sem nenhum. Agora cada um desses endereços vai para o setor da malha que contém o ponto. Foram 7.129.657 endereços realocados; 257 não caem em setor nenhum e ficam fora. Com a correção, a contagem de domicílios por projeto é **idêntica à do Artigo 3 em 97% dos projetos**.

Os resultados de 09/11 ficam substituídos pelos desta rodada. A mudança de universo está registrada na seção 13 do v0.5.

## Avisos antes de ler os números

1. **A base é provisória.** A BD-04 ainda não existe. Os scripts montam a base projeto × setor direto das fontes públicas, pelas regras das seções 2 a 5.
2. **O entorno principal está decidido (17/11), mas o resultado depende dele.** No lixo, a mediana de D vai de 0 na fronteira direta a 18,6 na região imediata. Por isso, as outras versões são relatadas ao lado da principal.
3. **Fica para a próxima rodada:**
   - o I de Moran, só como diagnóstico descritivo, fora dos testes (decisão para o v0.5.1);
   - a mineração (SIGMINE) e as glebas federais na Amazônia, que dependem de decisões pendentes da seção 12.

## Resultados (regra principal: universo do v0.5 e entorno de 17/11)

**H2. Mediana de D (pontos percentuais), com intervalo de 95% por bootstrap por município (2.000 repetições)**

| Item | n | Mediana de D | IC 95% | Pior | Igual | Melhor | Indefinido |
|---|---|---|---|---|---|---|---|
| Água | 6.719 | −0,3 | −0,4 a −0,2 | 1.186 | 4.678 | 855 | 410 |
| Esgoto | 6.708 | 3,4 | 2,7 a 4,4 | 2.401 | 2.930 | 1.377 | 421 |
| Lixo | 6.679 | 6,4 | 5,5 a 7,4 | 2.682 | 3.285 | 712 | 450 |
| Banheiro (exploratório) | 6.688 | −0,1 | −0,3 a 0,0 | 1.150 | 4.691 | 847 | 441 |

Os intervalos que valem são os desta tabela, de `h2_principal.csv`. A linha `principal` de `sensibilidades_h2.csv` vem de outra execução do bootstrap, e os limites diferem na segunda casa decimal (no esgoto, 2,66 a 4,38 aqui e 2,71 a 4,32 lá). As medianas e as classes são as mesmas.

**A H2 não se sustenta.** Ela prevê os assentamentos piores que o entorno na água e no acesso, e dentro da margem no esgoto e no lixo. Com o entorno de 17/11, esgoto e lixo ficam dentro da margem, como a H2 prevê. A água não bate: D fica perto de zero, em vez de acima de 10 pontos. O acesso, calculado em 24/11, também fica em zero (seção acima).

**Quadro 2: ocorre a "continuidade plena".** O critério é a mediana de D com valor absoluto até m em água, esgoto, lixo e acesso, e os quatro ficam dentro da margem (o acesso, na rodada de 24/11). É um dos resultados que refutam a tese, e o protocolo manda publicá-lo. No acesso, o resultado é provisório até a validação das classes de via e tem pouco poder de discriminação (seção do acesso, acima).

Os outros dois resultados de refutação não ocorrem:

- não há desvantagem geral;
- nenhum sinal se inverte entre as versões de entorno (município, fronteira direta, entorno puro, região imediata), a pureza ≥ 0,75 ou a água com chuva adequada. A mediana nula não tem sinal (protocolo v0.5.5); na fronteira direta, as três medianas são zeros exatos (`zeros_vizinhanca_imediata.csv`).

**H1 (carência alta ≥ 50%).** Não depende do entorno. Com a correção de 23/11, o phi de água × esgoto passa de 0,053 para 0,052; os outros não mudam. Pelo critério do protocolo, a H1 se sustenta: os três pares têm phi positivo e significativo a 5%.

| Par | phi | p (Fisher) |
|---|---|---|
| Água × esgoto | 0,052 | < 0,001 |
| Água × lixo | 0,040 | < 0,001 |
| Esgoto × lixo | 0,132 | < 0,001 |

A associação é fraca, sobretudo nos pares com água, e a significância vem do tamanho da amostra (7.130 projetos). No entorno municipal, os três pares também são positivos e significativos, com phi entre 0,09 e 0,21.

**Sensibilidades de entorno** (`sensibilidades_h2.csv`, mediana de D):

| Entorno | Água | Esgoto | Lixo |
|---|---|---|---|
| **Município por forma de ocupação (principal)** | **−0,3** | **3,4** | **6,4** |
| Município, sem forma de ocupação (principal até 10/11) | −0,2 | 4,2 | 11,9 |
| Fronteira direta (2.773 a 2.789 projetos com dado, conforme o item) | 0,0 | 0,0 | 0,0 |
| Entorno puro | 0,0 | 4,5 | 13,6 |
| Região imediata | −0,8 | 11,0 | 18,6 |

A sensibilidade `mesma_forma_ocupacao` das rodadas anteriores (água −0,2; esgoto 2,7; lixo 6,1) é a regra principal sem a troca pela região imediata e sem os limites do sigilo. A troca pela região imediata põe cerca de 200 projetos a mais no cálculo e explica a diferença no esgoto (3,4 contra 2,7).

**Regra do endereço pela coordenada** (pasta `regra_endereco/`). A regra principal põe cada endereço do CNEFE no setor do código do CNEFE e só usa a coordenada quando o código não existe na malha. O Artigo 3 põe todo endereço no setor que contém a coordenada. A sensibilidade aplica a regra do Artigo 3 a tudo o que depende do endereço: o peso setor → projeto, a condição "sem endereço em perímetro" do entorno e a(j).

| Item | Regra | n | Mediana de D | IC 95% por município | IC 95% por componente |
|---|---|---|---|---|---|
| Água | código (principal) | 6.719 | −0,3 | −0,4 a −0,2 | −0,5 a −0,2 |
| | coordenada | 6.715 | −0,3 | −0,5 a −0,2 | −0,4 a −0,2 |
| Esgoto | código (principal) | 6.708 | 3,4 | 2,7 a 4,4 | 2,9 a 4,2 |
| | coordenada | 6.704 | 3,4 | 2,6 a 4,3 | 2,8 a 4,1 |
| Lixo | código (principal) | 6.679 | 6,4 | 5,5 a 7,4 | 5,8 a 7,2 |
| | coordenada | 6.680 | 6,5 | 5,6 a 7,5 | 5,8 a 7,3 |

A leitura da H2, da H1 e do Quadro 2 não muda: continuidade plena nos três itens testados, sem desvantagem geral e sem troca de sinal.

**Fronteira direta nas duas regras e no Artigo 3:**

| Regra | Sem piso | Com piso de 30 domicílios com dado |
|---|---|---|
| Código do CNEFE (principal) | 3.376 (21/11: 3.378) | 2.914 (21/11: 2.917) |
| Coordenada | 3.349 (21/11: 3.356) | 2.901 (21/11: 2.904) |
| Artigo 3 (`vizinhanca_por_projeto_setor.parquet`, PR #104) | 3.350 | — |

No Artigo 3, o projeto entra quando tem pelo menos um setor de fronteira rural (5 a 8), de tipo 0 e com `dom_em_perimetro` = 0. Pela regra principal, 82 projetos divergem, quase todos pela atribuição do endereço (`fronteira_divergencias_projeto.csv` e `fronteira_divergencias_setor.csv`). Pela coordenada, 3.348 projetos coincidem. Em 21/11 restavam 10 divergências; com as correções 2 e 3, sobram 3, todas explicadas pelo Pedro na #11 (23/11):

- **PA0345000 e TO0071000:** faixa de 100 m. O Artigo 3 mede a faixa sobre a linha do perímetro simplificada por Douglas-Peucker com tolerância de 20 m; a F3, sobre o perímetro original. O setor do PA0345000 fica a 93,3 m da linha original e a 103,4 m da simplificada; o do TO0071000, a 105,8 m e 99,9 m.
- **MG0147000:** o endereço 35446166 está no perímetro, mas não cai dentro de nenhum polígono de setor da malha (no CNEFE, código 314270020000002P). Pela coordenada ele fica sem setor; pelo código, conta (32 domicílios contra 31).
- **Resolvidas em 23/11:** MB0019000, MB0044000, RO0163000, RJ0016000, RJ0028000 e RO0014000 (setor sem domicílio pela coordenada, correção 3) e BA0980000 (perímetro do BA0983000, correção 2).

**Domicílios por projeto** (`domicilios_por_regra.csv`). Pela coordenada, 29 projetos mudam de contagem, 28 para cima e 1 para baixo, com soma de +209 e mudança típica de 1 a 2 domicílios. Com o recorte do Artigo 3 de 12/11 (commit 764a119), a contagem bate com a do Artigo 3 em 7.096 dos 7.132 projetos pelo código e em 7.125 pela coordenada. A cópia de 06/11 (606b6bd) somava os domicílios uma vez por parte nos setores de várias partes (por exemplo, PA0583000: 3.005 nela, 653 na versão atual).

**Endereços que não caem em setor nenhum** (`enderecos_sem_setor.csv`). Pela coordenada, 1.649 endereços de domicílio ficam fora de todos os setores da malha, mesmo procurados nas outras UFs; outros 2.125 caem em setor de outra UF e entram por ela.

- 1.533 dos 1.649 têm código de setor que existe na malha. Na regra principal, eles ficam no setor do código e entram no N(s) desse setor. Os outros 116 ficam fora nas duas regras.
- 17 estão dentro de algum perímetro. Na regra principal, 14 deles entram na contagem de projeto: 12 na RESEX Marinha Caeté-Taperaçu (PA0046000), fora do universo, e 2 no PA Redonda (CE0007000), o único projeto do universo afetado (a contagem cai 2 pela coordenada). Os outros 3 são do PA Pedro Ramalho (MS0106000), têm código fora da malha e ficam fora nas duas regras.

**Outras sensibilidades.** A leitura se mantém:

- no universo do v0.4 (água −0,4; esgoto 3,6; lixo 6,7);
- no universo inteiro do Artigo 3;
- com Reconhecimento;
- nas coordenadas de nível 1 a 3;
- na margem de 15 pontos;
- sem a forma "Em Obtenção – T.Coop.Tec. SPU": saem os 280 projetos dessa forma que estão no universo do v0.5, dos 314 da relação. Fica água −0,4, esgoto 3,5 e lixo 6,7;
- com o bootstrap por componente conexa no lugar do bootstrap por município. A componente junta os projetos da relação que dividem setor e é montada a partir do `ps.parquet`: são 3.740 componentes no universo, 2.622 delas com um projeto só, contra 1.892 municípios. As medianas não mudam. Os intervalos ficam em −0,5 a −0,2 na água, 2,9 a 4,2 no esgoto e 5,8 a 7,2 no lixo.

As duas últimas usam um gerador aleatório próprio, para não mudar os intervalos das outras linhas.

**Três sensibilidades mexem no lixo** (correção de 16/12; até aqui o README dizia que a leitura se mantinha na pureza e na margem de 5). A H2 continua sem sustentação nas três:

- **margem de 5 pontos:** a mediana do lixo fica em 6,7, acima da margem, e a continuidade plena deixa de ocorrer. É 6,7, e não 6,4, porque a margem muda os projetos com classe definida (6.703 contra 6.679);
- **pureza:** a mediana do lixo sobe para 8,5, 8,8 e 9,0 com pureza ≥ 0,5, 0,75 e 0,9. Com 0,75, o IC (7,4 a 10,2) cruza a margem. Água e esgoto quase não mudam;
- **projetos com agrovila (1.141):** a mediana do lixo é 12,5 (IC 8,7 a 16,0), acima da margem, com o intervalo cruzando a margem; esgoto 5,2 e água −0,5.

Os pontos que mudam:

- Água no corte estrito (poço raso e nascente como carência): a mediana de D sobe para 1,9.
- Lixo no corte de sensibilidade (só terreno baldio ou outro destino): fica em −0,9.
- Esgoto com fossa rudimentar adequada: fica em −0,5.

O diferencial positivo no lixo e no esgoto vem quase todo da queima ou enterro na propriedade e da fossa rudimentar.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `scripts/f3_00` a `f3_06` | Pipeline completo, das fontes públicas aos testes e à correspondência dos universos |
| `scripts/f3_07_regra_endereco.py` | Sensibilidade da regra do endereço pela coordenada e diagnóstico da fronteira direta contra o Artigo 3 |
| `h2_principal.csv`, `h2_por_regiao.csv` | H2 e classes por item; por região |
| `h1_projetos.csv`, `h1_entorno.csv`, `h1_sens_alta.csv`, `h1_projetos_com_banheiro.csv` | H1 |
| `sensibilidades_h2.csv` | Uma regra alterada por vez (seção 10) |
| `perfis.csv` | Carência alta ou baixa × classe do diferencial (seção 9) |
| `diferencial_projeto.csv` | p, E, D (central e limites do sigilo) e classe por projeto |
| `matriz_indicadores_A3.csv` | **Entrega ao Artigo 3**: indicadores, entorno, diferencial, classe, pureza, agrovila, marcações e controles. Sem ordenação de projetos (seção 7) |
| `correspondencia_universos_A2_A3.csv` e `.md` | Universo de cada projeto nos dois artigos (v0.4, v0.5 e Artigo 3), com o motivo de cada diferença |
| `agrovilas_fora_perimetro.csv` | 8.1: dos 2.085 setores de agrovila, 534 não têm endereço em perímetro público (398 no Nordeste) |
| `fase_por_idade.csv` | 8.5: dos 5.846 projetos com 15 anos ou mais em 31/07/2022, 527 estão na fase 07 |
| `resumo.json` | Números principais da rodada |
| `scripts/f3_08_acesso.py`, `scripts/osm_extrai_vias.py` | Acesso (seção 6), com SNV e OpenStreetMap lido por recortes |
| `scripts/conferencia_acesso_forca_bruta.py` | Conferência: distância do passo 8 contra força bruta numa amostra de endereços |
| `acesso_projeto.csv`, `h2_acesso.csv`, `acesso_resumo.json`, `osm_md5.txt` | Acesso por projeto; medianas por limiar e região; resumo com o Quadro 2 nos quatro itens; MD5 dos recortes do OSM |
| `scripts/f3_09_descritivas.py` | Perfis por grande região e por Superintendência, indicadores de apoio de água, diferencial por idade e fase |
| `scripts/f3_10_aneis_urbano.py` | Pares setor × projeto dos anéis de 2, 5 e 10 km e setores rurais a até 5 km de área urbana |
| `scripts/f3_11_moran.py` | I de Moran do diferencial (diagnóstico) |
| `perfis_por_regiao.csv`, `apoio_agua.csv` | Descritivas da seção 9 e da seção 6 por grande região |
| `perfis_por_superintendencia.csv`, `diferencial_por_idade_fase.csv` | Perfis e mediana de D por Superintendência; mediana de D por faixa de idade e pela fase 07 |
| `sensibilidades_entorno_aneis_urbano.csv` | Anéis e exclusão dos setores a até 5 km de área urbana (gerado por `scripts/f3_13_sensibilidades_aneis_urbano.py`) |
| `moran_diferencial.csv` | I de Moran por item, com todos os projetos e com um por componente |
| `regra_endereco/` | Sensibilidade da regra do endereço: `h2_principal.csv`, `sensibilidades_h2.csv` e `resumo.json` pela coordenada; `fronteira_divergencias_projeto.csv` e `fronteira_divergencias_setor.csv` (regra principal contra o Artigo 3); `domicilios_por_regra.csv`; `enderecos_sem_setor.csv`; `regra_endereco_resumo.json` |
| `amostra_constante_escalas.csv`, `amostra_constante_pareado.csv`, `limites_contaminacao.csv` | Passo 12 (29/11): mediana de D com os mesmos projetos em todas as escalas, comparação pareada e trocas de classe, e limites da contaminação |
| `scripts/f3_12b_zeros_vizinhanca.py`, `zeros_vizinhanca_imediata.csv` | Passo 12b (16/12): partes com D < 0, = 0 e > 0 na fronteira direta e composição dos zeros (carência nula ou total dos dois lados) |
| `scripts/f3_13_sensibilidades_aneis_urbano.py` | Passo 13 (16/12): refaz as rodadas dos anéis e da proximidade urbana e grava `sensibilidades_entorno_aneis_urbano.csv` |

## Como reproduzir

```
python3 -I f3_00_extrai_censo.py <caracteristicas_domicilio2_BR.zip> <basico_BR.zip> <work>
python3 -I f3_01_universo.py <relacao_sipra.csv> <Assentamento_Brasil.parquet> <work> <estados_por_projeto.json>
python3 -I f3_02_setor_projeto.py <BR_setores_CD2022.gpkg> <pasta CNEFE por UF> <work>
python3 -I f3_03_carencia_setor.py <work>
python3 -I f3_04_projeto_entorno.py <work>
python3 -I f3_05_testes.py <work> <saida> <data da rodada, AAAA-MM-DD>
python3 -I f3_06_correspondencia_universos.py <insumos_artigo_03> <saida>/matriz_indicadores_A3.csv <saida>/correspondencia_universos_A2_A3.csv
python3 -I f3_07_regra_endereco.py <BR_setores_CD2022.gpkg> <pasta CNEFE por UF> <work> <vizinhanca_por_projeto_setor.parquet> <recorte_por_assentamento.csv> <saida>/regra_endereco <saida>/regra_endereco <data da rodada>
```

O passo 7 copia a work para `<work>_ponto`, refaz nela o peso setor → projeto pela coordenada e roda os passos 4 e 5 sobre a cópia. A work e as saídas principais não mudam. A rodada de 23/11 usou a data 2026-11-23, com Python 3.13, pandas 2.2.3, numpy 2.1.3, geopandas 1.0.1, pyogrio 0.13.0, pyarrow 26.0.1, scipy 1.18.1 e shapely 2.2.0. Com essas versões, os scripts de 21/11 reproduzem byte a byte as saídas de 21/11.

Passos acrescentados em 23/11 (noite), depois do passo 7:

```
python3 -I f3_09_descritivas.py <work> <saida> <relacao_sipra.csv>
python3 -I f3_10_aneis_urbano.py <BR_setores_CD2022.gpkg> <work>
python3 -I f3_11_moran.py <work> <saida>
```

Acesso (24/11), com o OSM em recortes:

```
for f in <pasta dos .osm.pbf>/*.osm.pbf; do python3 -I osm_extrai_vias.py $f <pasta_vias>/$(basename $f .osm.pbf).parquet; done
python3 -I f3_08_acesso.py <BR_setores_CD2022.gpkg> <pasta CNEFE por UF> <work> <dnit_snv__snv_202607A.parquet> <saida> <pasta_vias> 2026-11-23
```

O 6º argumento também aceita um ou mais `.osm.pbf` separados por vírgula. A rodada começou às 23h47 de 23/11 e terminou às 0h54 de 24/11, com 8 GB de RAM; por isso a data em `acesso_resumo.json` é 2026-11-23, a mesma do OSM.

Para os anéis, copie a work, troque `fronteira.parquet` por `aneis_<d>km.parquet` e rode os passos 4 e 5 na cópia; a linha `entorno_fronteira` passa a ser o anel. Para a proximidade urbana, copie a work, grave `setores_urbanos_5km.parquet` como `setores_fora_do_entorno.parquet` e rode os passos 4 e 5 na cópia.

Amostra constante e limites da contaminação (29/11), depois dos passos 0 a 5:

```
python3 -I f3_10_aneis_urbano.py <BR_setores_CD2022.gpkg> <work>
# para cada d em 2, 5 e 10: cópia da work com aneis_{d}km.parquet no lugar de fronteira.parquet, e o passo 4 nela
python3 -I f3_04_projeto_entorno.py <work_anel{d}>
python3 -I f3_12_amostra_constante_limites.py <saida> <work> <work_anel2> <work_anel5> <work_anel10>
```

Zeros da vizinhança imediata e anéis e proximidade urbana (16/12), depois dos passos 0 a 5 e do passo 10:

```
python3 -I f3_12b_zeros_vizinhanca.py <saida> <work>
python3 -I f3_13_sensibilidades_aneis_urbano.py <work> <pasta dos scripts> <saida> 2026-11-23
```

O passo 13 cria `<work>_anel2`, `<work>_anel5`, `<work>_anel10` e `<work>_urbano`, que podem ser apagadas depois. A data 2026-11-23 é a da rodada que gerou o arquivo da pasta e só entra no `resumo.json` das cópias.

Sem o 4º argumento, o passo 1 usa o universo do v0.4. Duas execuções dos passos 4 e 5 deram CSVs idênticos byte a byte, e duas execuções do passo 7 também.

**Requisitos:**

- Python 3 com pandas, geopandas, pyarrow e scipy;
- cerca de 8 GB de RAM, porque o passo 2 roda por UF;
- uns 10 minutos para o passo 2 e outros 10 para o passo 7.

**Fontes:**

- **IBGE:**
  - Agregados por Setores Censitários 2022 (`basico_BR_20260520`, `caracteristicas_domicilio2_BR_20250417`);
  - malha `BR_setores_CD2022.gpkg` registrada no `MANIFESTO` da v0.1-dados e baixada do geoftp do IBGE em 21/11/2026 (1.486.434.304 bytes, SHA-256 `7709750446c5fa2333afa460256c2b0dc0b73bcc3f5226b9650300d02f1db265`). Até 17/11 a F3 usou a malha com atributos do FTP do IBGE (`7b961b05…`), com os mesmos resultados;
  - CNEFE 2022 por UF (`Arquivos_CNEFE/CSV/UF`).
- **INCRA:**
  - perímetros da v0.1-dados (`incra_perimetros__Assentamento_Brasil.parquet`), todos os 8.096 projetos com perímetro válido;
  - relação do SIPRA de 06/03/2026 (Relatório 0227, `assentamentos-geral.csv`).
- **Artigo 3:**
  - lista dos 7.134 projetos (`estados_por_projeto.json`, commit 606b6bd);
  - vizinhança por projeto e setor (`data/processed/artigo_03/vizinhanca/vizinhanca_por_projeto_setor.parquet`, PR #104) e recorte por assentamento (`data/processed/artigo_03/insumos/recorte_por_assentamento.csv`, commit 764a119), usados só nos passos 6 e 7. Os passos 6 e 7 também leem `sipra_projetos.csv` e `uf_geografica.csv` da mesma pasta.

Os SHA-256 estão em `fontes_sha256.txt`.

## Escolhas de implementação para conferir

São pontos que o protocolo não fixa. Ficam aqui para o Pedro e o Lucas conferirem.

- **Peso do setor no projeto.** É n(s, j), o número de endereços do setor dentro do projeto. A pureza é a média de f(s, j) com esse mesmo peso.
- **Setor de cada endereço.**
  - Vale o código do CNEFE quando ele existe na malha de 2022.
  - Quando não existe, vale o setor que contém o ponto.
  - O Artigo 3 usa sempre o ponto. Essa regra está como sensibilidade (passo 7) e precisa ser fixada como comum aos dois artigos.
- **Tamanho mínimo.** São os domicílios com dado, calculados como Σ f(s, j) · domicílios do setor; abaixo de 10, o projeto é indefinido no item. Projeto com mais de 50% do peso sem dado sai do item.
- **Sigilo.**
  - O total do setor vem do primeiro grupo sem "X", nesta ordem: canalização, A + B + C, fontes, banheiro, esgoto e lixo. Usar banheiro, esgoto e lixo é extensão da regra da água, que só prevê canalização e A + B + C. Por isso a contagem de carência de água sai exata em 84% dos setores com "X", contra 69% no teste de 28/10.
  - Os limites ficam apertados pelo resíduo.
  - Os limites de D comparam os dois casos extremos, com todos os "X" valendo 1 ou todos valendo 2, no projeto e no entorno.
- **Entorno em projeto com mais de um município.** É a média dos entornos municipais, com peso pelos endereços do projeto em cada município.
- **Fronteira direta.**
  - São os setores elegíveis a até 100 m do perímetro original do próprio projeto (sem simplificar), com ao menos um domicílio do CNEFE (`dom_setor > 0`, desde 23/11) e piso de 30 domicílios com dado.
  - Com a correção dos endereços, mais setores vizinhos passam a ter endereço dentro de algum perímetro e deixam de ser elegíveis. A fronteira direta cobre 2.914 projetos com o piso de 30 domicílios com dado. Sem o piso, 3.376 projetos do universo têm pelo menos um setor de fronteira elegível.
- **Entorno principal (17/11).**
  - a(j) conta como "aglomerado" todo endereço do projeto fora de setor CD_SIT 8, inclusive em agrovila e em setor urbano. Foi a decisão para o v0.5.1.
  - Dentro de cada forma, o entorno é a média dos municípios do projeto, com peso pelos endereços daquela forma em cada município.
  - Quando a forma não tem entorno em nenhum município nem na região imediata, o peso dela passa para a outra forma.
- **Mesma forma de ocupação (sensibilidade antiga).** Calcula D separado em cada parte do projeto e soma com peso pelos endereços, sem a troca pela região imediata. Fica em `sensibilidades_h2.csv` para comparação.
- **H1 no entorno.** A unidade é o entorno municipal, uma linha por município do estudo.
- **Perímetros.** São 8.215 polígonos, que formam 8.096 projetos com perímetro válido. Todos entram na condição "sem endereço em perímetro" desde 23/11; 6 deles não têm projeto na relação do SIPRA. A Base Pública cita 8.090 projetos, que são os da relação.
