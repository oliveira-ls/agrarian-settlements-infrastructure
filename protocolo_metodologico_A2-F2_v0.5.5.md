# Protocolo metodológico A2-F2 v0.5.5 · Artigo 2

28/10/2026 (v0.2), revisado em 05/11 (v0.2.1), 06/11 (v0.2.2), 09/11 (v0.4, com o v0.3 de 28 e 29/10), 10/11 (v0.5), 17/11 (v0.5.1), 21/11 (v0.5.2), 23/11 (v0.5.3), 24/11 (v0.5.4) e 16/12/2026 (v0.5.5) · @RAFAEL

## 1. O que muda e regra de registro

O v0.2 fixa o corte de água decidido em 27 e 28/10. Também incorpora as decisões da S1 (15/10) e deixa o entorno com o Pedro e o Lucas. É a entrega do item A2-F2, com prazo em 29/10/2026. O resto segue o v0.1 (12/10).

**O que muda no v0.4 (09/11).** Depois do registro do v0.2 (commit 31f3f7e, 28/10), o protocolo seguiu em duas linhas paralelas: o v0.3, no Drive (28 e 29/10), e o v0.2.1 e o v0.2.2, no repositório (05 e 06/11). O v0.4 junta as duas. Não há mudança de corte, limiar ou teste da regra principal, e nada novo foi calculado (seção 13).

- **Do v0.3:** fase 07 como “Assentamento Consolidado”, pela legenda de 2010 (seção 2); o SIPRA como registro administrativo (seção 2); implantação e criação (seção 2); glebas públicas federais no entorno amazônico (seções 4 e 10); hipótese de cobertura refinada e marcação de mineração (seção 8.1); remissões corrigidas à IN 106 e tabela de fase por idade (seção 8.5); quatro limites (seção 11); dois pendentes (seção 12).
- **Do v0.2.1 e do v0.2.2:** “Não é imputação” (seção 3); “entorno puro” (seção 4); a fala da S1 na discussão (seção 6); resultado da cobertura (seção 11); pendente de esgoto (seção 12).

**O que muda no v0.5 (10/11).** O universo passa a partir da mesma lista-base do Artigo 3 (protocolo 2.1, seção 4, portão 1), com uma regra a mais: criação até 31/07/2022, a data de referência do Censo (seção 2). Entram as “outras formas” e “Em Obtenção – T.Coop.Tec. SPU”; vale a lista de modalidades do Artigo 3; o mínimo de 10 domicílios do CNEFE passa ao universo; sai o projeto reconhecido “tão-somente” para o PRONAF. Nenhum corte de carência, limiar ou teste muda. Como a F3 já tinha rodado, a mudança está registrada como desvio (seção 13).

**O que muda no v0.5.1 (17/11).** Fecha cinco pendentes da seção 12 com as respostas do Pedro na issue #11 (12/11) e as escolhas do Rafael de 17/11. Nenhum corte, limiar ou teste da regra principal muda. Como o entorno foi fixado depois das análises iniciais, a mudança está registrada como desvio (seção 13).

- **Entorno principal:** rural do município, ponderado pela forma de ocupação do projeto; as demais versões ficam como sensibilidade (seções 4 e 10).
- **Corte comum com o Artigo 3** fechado, e esgoto relatado com a regra principal e a sensibilidade lado a lado (seção 6).
- **Fase 07** definida pela titulação de mais da metade das famílias (seção 2).
- **Forma SPU** descrita, com a sensibilidade sem ela (seções 2 e 10).
- **Agrovilas:** resultado do teste de cobertura (seção 8.1).
- **I de Moran** só como diagnóstico descritivo (seção 8.4); bootstrap por componente como sensibilidade (seções 7 e 10).

**O que muda em relação ao v0.1:**

| Ponto | v0.1 | v0.2 |
| --- | --- | --- |
| Corte de água | Carência: carro-pipa, rios e outra. Chuva adequada | Carência: chuva, carro-pipa, rios e outra. Chuva em linha própria. Três sensibilidades (seção 6) |
| Indicadores de apoio de água | Canalização, se houvesse cruzamento | Classe C (sem ligação) como indicador de oferta. Classe B (ligado, mas usa outra fonte) como achado exploratório. C4 e Plansab como intervalo |
| Sigilo (“x”) | 1,5, limites 1 e 2 | Primeiro, recuperação exata por subtração; o resto fica em 1,5, com limites 1 e 2 |
| Agrovila | Fora do entorno; subamostra de robustez | Os mesmos usos, mais comparação com o resto do PA e teste de cobertura |
| H3 e H4 | Hipóteses testadas | H3 vira controles; H4 vira premissa (S1) |
| Reconhecimento | Sensibilidade | Fora da análise principal; sensibilidade em apêndice (S1) |
| Entorno | Definido no protocolo | Regras do v0.1 mantidas; a operacionalização fica com o Pedro e o Lucas |

**Regra de registro.** Continua a do v0.1.

1. O protocolo é versionado no repositório da frente antes de qualquer cálculo de carência ou diferencial por projeto. O commit, com data, é a evidência do A2-F2.
2. Antes do registro, a base só serve para engenharia: chaves, contagens e dicionários.
3. Os limiares são fixos. Os valores alternativos entram só como sensibilidade (seção 10).
4. Todo resultado previsto é publicado, inclusive os que refutam a tese.

Dois cálculos nacionais por setor foram feitos antes do registro e estão declarados na seção 13. Só dados públicos do IBGE e do INCRA entram, e nenhum microdado sob sigilo.

## 2. Universo e unidade

**A unidade é o projeto de assentamento**, representado pelo perímetro da camada pública do INCRA. Os 8.096 polígonos são unidos pelo código do projeto no SIPRA e formam 8.090 projetos. Polígonos sem código válido ficam fora e entram no registro de auditoria.

**Universo principal:** projetos com perímetro, criados até 31/07/2022 (data de referência do Censo 2022). Desde o v0.5 (10/11), o universo parte da lista do Artigo 3 (protocolo 2.1, seção 4, portão 1): projetos federais com perímetro, forma de obtenção diferente de Reconhecimento, modalidade de projeto de reforma agrária criado pelo INCRA na legenda do SIPRA (PA, PAE, PDS, PCA, PIC, PAC, PAQ, PAD, PAR, PAF, PC e PDAS; fora da legenda, entram os de Desapropriação), ao menos 10 domicílios do CNEFE dentro do perímetro, e fora o projeto reconhecido “tão-somente” para o PRONAF. O Artigo 2 acrescenta uma regra: criação até 31/07/2022. A diferença entre os universos dos dois artigos é só essa, e a tabela de correspondência por projeto fica no repositório.

- **Reconhecimento fica fora da análise principal** (S1, 15/10). Entra como sensibilidade em apêndice. São 1.685 dos 9.964 projetos da relação de 06/03/2026, com 87% da área desse grupo no Norte.
- **Projetos criados depois de 31/07/2022 ficam fora. “Em Obtenção – T.Coop.Tec. SPU” entra desde o v0.5 (291 projetos com perímetro), como no Artigo 3.** Na relação de 06/03/2026 são 314 projetos (307 PAE, 5 PDS e 2 PA), 310 deles no Pará (265 na SR de Belém e 45 na de Santarém), criados de 2005 a 2015 e quase todos (305) na fase 03. São projetos agroextrativistas em terra da União, onde o rio como fonte de água faz parte do modo de vida ribeirinho, o que pode inflar a carência de água do Norte. Por isso a seção 10 tem a sensibilidade “sem a forma SPU” (v0.5.1). O que a forma registra no processo de obtenção fica pendente com o INCRA (seção 12).
- **Forma em branco entra, com marcação própria.** Sensibilidade sem esses projetos.
- **Outras formas** (Transferência, Discriminação, Confisco, Adjudicação etc.) somam 377 projetos na relação de 2026, entre eles Cessão Gratuita e Escritura Pública de Doação. **Entram no universo principal desde o v0.5, como no Artigo 3**. Dos 377, 348 foram criados até 31/07/2022, e 89,4% desses têm perímetro (seção 8.1).
- **Projetos sem endereço de domicílio do CNEFE dentro do perímetro** saem da análise de carência, mas ficam na análise de cobertura. Desde o v0.5, o universo exige ao menos 10 domicílios do CNEFE dentro do perímetro, como no Artigo 3.

**Distribuição do universo**, aproximada pela relação de 06/03/2026, sem Reconhecimento e Em Obtenção: 7.965 projetos, 56 milhões de ha e 811 mil famílias assentadas.

| Região (pela Superintendência) | Projetos | Área | Famílias assentadas |
| --- | --- | --- | --- |
| Norte | 22,1% | 67,6% | 41,0% |
| Nordeste | 46,7% | 16,6% | 34,1% |
| Sudeste | 7,6% | 1,9% | 4,5% |
| Sul | 8,8% | 1,3% | 3,9% |
| Centro-Oeste | 14,8% | 12,6% | 16,4% |

Ler a relação do SIPRA exige quatro cuidados (aviso ao Lucas):

- No CSV, as colunas de famílias estão trocadas. Vale a ordem do PDF: a coluna 5 é de assentadas e a 6, de capacidade.
- As áreas de SP0406000 e SE0046000 são impossíveis e ficam fora das somas de área.
- As fases 07 e 10 não estão na legenda do dicionário, que vai de 00 a 06. Na legenda do Relatório 0227 do SIPRA (29/06/2010), 07 é “Assentamento Consolidado” (583 projetos na relação de 2026). A legenda, reproduzida pela CNA em 2016, define a fase 07 pela titulação de mais da metade das famílias; ela não mede a consolidação por prazo da Lei 8.629/1993, art. 17, § 6º (v0.5.1). A fase 10 (4 projetos) segue sem significado conhecido e fica como categoria própria até a confirmação com o INCRA.
- **O SIPRA é registro administrativo, não observação.** Na Superintendência do Sul do Pará, registra 21.534 lotes a mais que famílias, que na prática são lotes vendidos e ocupados informalmente (TERENCE, 2022, p. 118). Fase, capacidade e famílias entram só de forma descritiva e na análise de cobertura.

**Datas.** A idade do projeto é medida em 31/07/2022, pela data de criação. A data de obtenção é só descritiva.

**Implantação e criação (v0.3).** A lei conta os 15 anos da “implantação” (Lei 8.629/1993, art. 17, § 6º; IN 106/2021, art. 7º) e, para os projetos antigos, da “criação” (§ 7º). A relação traz a data de criação (portaria), que fica como regra. Ela pode superestimar a idade de projetos implantados depois da portaria, e isso entra como limite (seção 11).

## 3. Do setor ao assentamento

**Cada setor pesa pelos endereços de domicílio do CNEFE que caem dentro do perímetro.** Para cada setor *s* com endereços dentro do projeto *j*, os termos são:

- n(s, j): endereços de domicílio particular de *s* dentro de *j*;
- N(s): total desses endereços em *s*;
- f(s, j) = n(s, j) / N(s): fração do setor que está dentro do projeto.

A proporção de domicílios com carência no item *k* é a média ponderada das proporções dos setores:

```latex
p(j,k) = \frac{\sum_s n(s,j)\, p(s,k)}{\sum_s n(s,j)}
```

Supõe-se que a carência é uniforme dentro do setor, e isso é declarado como limite (REITER; JEHLING; HECHT, 2023).

- **Espécie de endereço:** só domicílio particular. O CNEFE não separa domicílios ocupados de vagos, o que fica como limite.
- **Setor do endereço (10/11):** vale o código de setor do CNEFE quando ele existe na malha de setores de 2022. Quando não existe, caso de 7,9% dos endereços de domicílio do país, vale o setor da malha que contém o ponto. Os 257 endereços que não caem em setor nenhum ficam fora. Com essa regra, a contagem de domicílios por projeto é idêntica à do Artigo 3 em 7.096 dos 7.132 projetos (99,5%; recorte do Artigo 3 de 12/11, commit 764a119; seção 13).
- **Setor de várias partes (23/11):** a malha de 2022 guarda 914 setores em mais de uma feição (4.681 linhas a mais). Cada setor entra uma vez, com os atributos da malha, que são iguais entre as partes. Até 21/11, a carência desses setores entrava repetida uma vez por parte no projeto e no entorno (seção 13).
- **Qualidade da coordenada:** a regra principal usa todos os níveis. Uma sensibilidade usa só os níveis 1 a 3. Projetos com mais de 20% dos endereços acima do nível 3 são marcados.
- **Tamanho mínimo:** o projeto só recebe diferencial se tiver ao menos 10 domicílios com dado.

### Sigilo (decisão 3, 28/10)

O IBGE publica o zero como “0” e, nas variáveis de água, nenhuma célula traz 1 ou 2. Por isso “x” vale exatamente 1 ou 2. Em 28/10, só olhando a estrutura das variáveis, conferiu-se que, nos 194.587 setores sem “x”, a soma das fontes é sempre igual à soma da canalização e a A + B + C.

1. **Setor com menos de 5 domicílios** (tudo omitido): sai do cálculo, e o peso dos seus endereços é registrado como “sem dado”. Projeto com mais de 50% do peso sem dado é marcado e sai do item.
2. **Recuperação exata por subtração.**
   - Se houver um só “x” no grupo, o valor é o total do setor menos as demais células. O total vem de outro grupo sem “x”: canalização (V00199 a V00201) ou A + B + C (V00111, V00463 e V00464).
   - Com dois “x” ou mais, o resíduo resolve os casos em que todos valem 1 ou todos valem 2. Nos demais, estreita o intervalo.
   - No teste, 45% dos “x” das fontes foram recuperados exatos, e a contagem de carência ficou exata em 69% dos setores com “x”.
3. **O que restar recebe 1,5**, com limites 1 e 2. A carência do projeto é calculada nos três casos. O projeto cuja classe muda entre os limites é “indefinido” (seção 7).

   **Não é imputação.** O “x” não é dado ausente, porque o IBGE publica que a célula vale 1 ou 2. A recuperação por subtração é exata. O 1,5 é um ponto dentro de um intervalo conhecido, e os testes são repetidos nos dois limites. Por isso o protocolo fala em tratamento de células sob sigilo, e não em imputação. Isso atende à cautela do Pedro na S1 (15/10) contra imputar dado ausente em bases massivas. [confirmar com o Pedro]

## 4. O entorno

**Entorno principal (v0.5.1, 17/11): o rural do município, ponderado pela forma de ocupação do projeto** (proposta do Pedro na issue #11). A escolha segue a cobertura, não o resultado: pela fronteira direta, 3.784 dos 7.134 projetos ficam sem setor vizinho. As demais versões entram como sensibilidade (seção 10). Como a escolha veio depois das análises iniciais, ela está registrada como desvio (seção 13). As regras mínimas abaixo valem para todas as versões.

**Regras mínimas (do v0.1):**

1. **Situação rural**, nos códigos de CD_SIT 5, 6, 7 ou 8: povoado, núcleo rural, lugarejo e área rural exclusive aglomerados.
2. **Tipo não especial** (CD_TIPO = 0). Isso exclui agrovilas, agrupamentos indígenas e quilombolas e instituições.
3. **Nenhum endereço de domicílio do CNEFE dentro de qualquer perímetro** da camada pública: todos os 8.096 projetos com perímetro válido, inclusive os 6 perímetros sem projeto no SIPRA. Até 21/11, a F3 só olhava os perímetros de projetos da relação (8.090; seção 13).
4. **Mesmas regras de sigilo e de ponderação** da seção 3.

**Acréscimo do v0.2: comparar a mesma forma de ocupação.** O cálculo nacional de 27/10 mostrou que a agrovila se parece com o aglomerado rural, e não com o rural em geral. Por isso, a comparação precisa respeitar a forma de ocupação:

- parte do PA em setor de aglomerado ou agrovila, comparada com aglomerado rural (CD_SIT 5 a 7);
- parte do PA em área dispersa, comparada com rural disperso (CD_SIT 8).

**Ponderação pela forma de ocupação (v0.5.1).** O Rafael avisou o Pedro e o Lucas em 27/10, e a resposta do Pedro (12/11) foi a ponderação. Para cada projeto j e item k:

```latex
e(j,k) = a(j)\, e_A(k) + [1 - a(j)]\, e_D(k)
```

Aqui a(j) é a fração dos endereços do projeto fora de setor rural disperso (CD_SIT 8), ou seja, em aglomerado rural, agrovila e o pouco que cair em setor urbano. e_A é a carência no entorno municipal em aglomerado rural (CD_SIT 5 a 7) e e_D, no rural disperso (CD_SIT 8). Quando o entorno municipal de uma forma tem menos de 30 domicílios com dado, essa forma usa a Região Geográfica Imediata. Em projeto com mais de um município, o entorno é a média dos entornos municipais, com peso pelos endereços do projeto em cada município.

**Versões de sensibilidade do entorno (v0.5.1)**, a partir do que ficou em aberto na S1 (15/10):

- **fronteira direta:** setores rurais elegíveis a até 100 m do perímetro do próprio projeto (buffer do perímetro original, sem simplificar), com ao menos um domicílio do CNEFE no setor (`dom_setor > 0`, regra do Artigo 3 adotada em 23/11) e piso de 30 domicílios com dado. Era a postura conservadora defendida pelo Rafael na S1;
- **entorno puro:** setores rurais que não fazem divisa com nenhum perímetro (Rafael, S1);
- **rural do município sem a ponderação**, a regra provisória das análises iniciais;
- **sem setores a menos de 5 km de área urbana:** documenta a proximidade urbana como fonte de contaminação (pedido do Daniel). Fica adiada até a base ter a distância à área urbana.

**Variantes de sensibilidade do v0.1:**

- anel de 2, 5 e 10 km em volta do perímetro;
- Região Geográfica Imediata, usada também como alternativa quando o entorno municipal tem menos de 30 domicílios com dado.

**Projetos estaduais.** Itesp, Iterj e outros não estão na camada do INCRA e podem cair no entorno. Isso fica como limite declarado.

**Amazônia Legal: glebas públicas federais (v0.3, 29/10).** No Norte, parte do entorno rural pode ser terra pública federal sem destinação ou apropriada irregularmente, e não agricultura familiar estabelecida (TERENCE, 2018, cap. 5). Proposta de sensibilidade: na Amazônia Legal, separar os setores do entorno com a maior parte dos endereços em glebas públicas federais, pela camada do acervo fundiário do INCRA, dos demais setores, e calcular o diferencial com cada grupo. **[confirmar com o Pedro e o Lucas]** a camada e a regra de corte (maioria dos endereços ou centroide do setor).

## 5. Contaminação, transbordamento e agrovila

**A pureza mede quanto dos setores usados pelo projeto está de fato dentro dele.** É a média de f(s, j), ponderada pelos endereços internos. Pureza 1 significa que todos os setores estão inteiros dentro do perímetro.

```latex
P(j) = \frac{\sum_s n(s,j)\, f(s,j)}{\sum_s n(s,j)}
```

- **Regra principal:** todos os projetos.
- **Robustez 1:** projetos com P ≥ 0,75. Alternativas: 0,5 e 0,9.
- **Robustez 2:** projetos com setor de agrovila que tenha ao menos um endereço dentro do perímetro.

A contaminação puxa o diferencial para zero. Se ele crescer em valor absoluto nas subamostras de pureza, isso indica contaminação.

**Transbordamento.** O tratamento é descritivo, como no v0.1. O diferencial é comparado entre o anel (2, 5 e 10 km), o município e a região imediata. Um diferencial menor no anel é compatível com transbordamento ou com semelhança entre áreas próximas, e as duas leituras são reportadas.

### Agrovila (decisão 2, 27/10)

O IBGE classifica como agrovila do PA (setor tipo 8) o setor com mais de 50 domicílios adensados de um projeto de assentamento. Em 2022 são 2.085 setores e 157 mil domicílios. Desses domicílios, 78% estão no Nordeste, região que reúne 34% das famílias assentadas. A agrovila entra no cruzamento geográfico do Pedro e do Lucas com cinco usos:

1. fica fora do entorno (seção 4);
2. define a subamostra de robustez 2;
3. recebe peso pelos endereços, como qualquer setor;
4. **comparação descritiva** entre a parte do PA em setor de agrovila e o resto do PA, separando os endereços do CNEFE internos ao perímetro;
5. **teste de cobertura:** um setor de agrovila fora de qualquer perímetro público indica um PA sem perímetro ou com perímetro errado. Isso alimenta a seção 8.1.

**Usos vedados:**

- **Identificar PAs.** A agrovila só cobre a parte adensada dos PAs maiores, o que daria viés otimista e quase só nordestino.
- **Confirmar a classe B.** O achado exploratório de B veio das próprias agrovilas.

## 6. Matriz de indicadores e cortes

**O corte de água está fechado (decisões 1, 1b e 4, de 27 e 28/10).** Na regra principal, o domicílio tem carência quando a forma principal de abastecimento é chuva, carro-pipa, rios e açudes, ou outra. Os demais itens seguem o v0.1.

**Quadro 1.** Indicadores, cortes e sensibilidades.

| Item | Carência (corte principal) | Sensibilidade | Fonte | Responsável pela norma |
| --- | --- | --- | --- | --- |
| Água | Forma principal: chuva (6), carro-pipa (5), rios e açudes (7), outra (8). Chuva também em linha própria | (a) Chuva adequada (apêndice). (b) Estrito: poço raso e nascente também como carência. (c) Ponto médio do JMP: metade dos poços rasos e nascentes. (d) Plansab: fonte + água não encanada, como intervalo | Censo 2022, por setor (V00111 a V00118; V00199 a V00201) | INCRA (consumo humano, IN 149, art. 3º) |
| Esgoto | Fossa rudimentar ou buraco; vala; rio, lago, córrego ou mar; outra forma; ou sem banheiro nem sanitário | Só vala, rio, outra e sem banheiro (fossa rudimentar como adequada) | Censo 2022, por setor (V00309 a V00316) | Sem dono normativo no INCRA |
| Banheiro | Sem banheiro de uso exclusivo | Só “nenhum banheiro, sanitário ou buraco” | Censo 2022, por setor (V00232 a V00238) | Crédito habitacional (IN 139) |
| Lixo | Não coletado | Só jogado em terreno baldio ou outro destino | Censo 2022, por setor (V00397 a V00402) | Município |
| Acesso | Endereço a mais de 5 km da via de tráfego permanente mais próxima (fonte e classes de via: desvio de 24/11, seção 13) | 2 e 10 km; distância contínua | CNEFE, SNV, OpenStreetMap | INCRA (estradas vicinais, IN 149) |
| Energia | Só contexto municipal | — | Censo Agropecuário 2017, Cadastro Único | Concessionária |

**Indicadores de apoio de água.** São descritivos e nunca entram nos testes.

| Indicador | Variável | Medida | Leitura |
| --- | --- | --- | --- |
| C, sem ligação à rede | V00464 | Sem incerteza de combinação | Oferta: o caso típico da obrigação da IN 149. Não é carência, porque um quarto do rural sem ligação tem poço profundo |
| B, ligado, mas usa outra fonte | V00463 | Sem incerteza de combinação | Rede que existe e não é a fonte principal. **Achado exploratório** de 27/10, das agrovilas (seção 13) |
| C4, sem ligação e com fonte de carência | V00464 e fontes | Intervalo: mínimo max(0, F − B); máximo min(F, C) | Grupo mais próximo da obrigação da IN 149 |
| Plansab: fonte + água não encanada | Fontes e V00201 | Intervalo: mínimo max(F, N); máximo min(F + N, domicílios fora da rede) | Supondo rede sempre encanada. **[conferir na Tabela 6804]** para os municípios do estudo |

F = domicílios com fonte de carência. N = domicílios com água não encanada. Quando a largura do intervalo passa da margem m, o projeto é “indefinido” nesse indicador. A versão do Plansab que conta também “só no terreno” para poço e nascente foi descartada: no rural disperso do Norte e do Nordeste, a largura passa de 10 pontos em metade dos domicílios.

### Notas ao corte de água

1. **O corte mede acesso a uma solução reconhecida pelas normas, não água segura.** Bain et al. (2014) encontraram contaminação fecal em 41% das fontes rurais e em 56% dos poços escavados protegidos. Em assentamentos, Canudos (GO) teve 27 de 27 poços com E. coli (SCALIZE et al., 2014) e Patos (PB), 20 de 23 cisternas (SILVA et al.). Parte da contaminação ocorre no armazenamento doméstico, que o Censo não mede.
2. **Chuva como carência segue a convenção:** IBGE (2024, p. 34, nota 8), PNSR, Plansab (só com canalização e segurança sanitária) e Senna et al. (2023). A escolha assume dois riscos: “punir” o sucesso do P1MC e inflar a carência nos lotes do semiárido. Há também tensão com o Decreto 9.606/2018, que apresenta a cisterna como resposta à “falta regular de água”. Gomes e Heller (2016) mostram ganho de acesso com o P1MC, mas falhas de qualidade e quantidade. A sensibilidade (a) mostra se o risco se concretizou, por exemplo se os assentamentos receberam mais cisternas que o entorno.
3. **Poço raso e nascente como adequados seguem a convenção** (IBGE, PNSR, Plansab), em resposta ao viés urbano (BUAINAIN; SILVEIRA, 2005). A sensibilidade (b) cobre a evidência de contaminação, e a (c) segue a regra do JMP para o Brasil.
4. **Definições do Manual de Entrevista CD-1.04 (pp. 31 a 34):**
   - a rede geral inclui serviço “por associações de moradores”, o que abrange sistema comunitário sem tratamento;
   - registra-se a fonte “mais utilizada”;
   - rede ligada que não abasteceu em nenhum dia dos últimos 12 meses conta como sem acesso;
   - o manual não diz como registrar cisterna enchida por carro-pipa.
5. **Peso regional.** A chuva pesa no Nordeste: 8% do rural e quase 10% do disperso. O poço raso pesa no Norte: 26% do rural, onde estão 41% das famílias assentadas.
6. **Fica fora do Censo:** a água da produção (barragem subterrânea, cisterna-calçadão, barreiro). Isso combina com a IN 149, que trata do consumo humano, mas deixa de fora a segurança hídrica da IN 138.

**Corte comum com o Artigo 3 (fechado no v0.5.1).** O corte comum é a classificação das formas de abastecimento (texto do Pedro, issue #11). A regra principal do Artigo 2 corresponde ao limite superior da carência de água no Artigo 3, e a sensibilidade com chuva adequada (a), ao limite inferior. Rede geral, poço profundo, poço raso e nascente são adequados nos dois artigos; carro-pipa, rios e açudes e outra são carência nos dois; a chuva armazenada é carência só no limite superior do Artigo 3. As sensibilidades “estrito” e ponto médio do JMP ficam só no Artigo 2. Os números por projeto não precisam coincidir: com o mesmo peso por domicílio do CNEFE, o ponto do Artigo 2 cai dentro do intervalo do Artigo 3.

**Esgoto: regra principal e sensibilidade lado a lado (v0.5.1).** O corte principal fica, com parecer favorável do Pedro. Como no rural ele pega 74% dos domicílios e a classificação da fossa rudimentar decide o item, o resultado do esgoto sai sempre com a regra principal e a sensibilidade com fossa rudimentar adequada na mesma tabela.

**A fala da S1 e a discussão do artigo.** Na S1 (15/10), o Rafael defendeu que, no rural, o poço escavado não é carência e a cisterna “aparece como solução”. A regra principal segue a primeira parte, com poço raso e nascente adequados. Diverge da segunda: a chuva entra como carência, por convenção, e a leitura “chuva adequada” fica em apêndice (sensibilidade a). A discussão do artigo retoma essa divergência de forma explícita e segue os três estágios combinados na reunião:

1. a origem histórica da convenção;
2. a crítica a partir do rural e do semiárido;
3. a proposta de readequação do conceito.

O alvo da crítica são os pontos em que a convenção pesa contra o rural, como a chuva e a cisterna enchida por carro-pipa. O poço raso fica fora desse alvo, porque o Censo só descreve a fonte e o corte já o trata como adequado. Entra também o argumento do crédito, levantado pelo Rafael na S1: a política para os assentamentos passou a oferecer crédito (PRONAF) no lugar de infraestrutura, e o poço feito com esse crédito é acesso à água viabilizado pela política. Isso alimenta o debate sobre a responsabilidade do INCRA, sem virar variável. [buscar a origem histórica da convenção (tarefa do grupo, S1)]

## 7. Diferencial, classificação e incerteza

**O diferencial é a carência no projeto menos a carência no entorno, em pontos percentuais.** Valor positivo significa assentamento pior.

```latex
D(j,k) = p(j,k) - e(j,k)
```

**Margem:** m = 10 pontos. Sensibilidades com 5 e 15 pontos.

**Classificação por item:**

- **pior que o entorno:** D > m;
- **igual ao entorno:** −m ≤ D ≤ m;
- **melhor que o entorno:** D < −m;
- **indefinido**, em quatro casos:
  - a classe muda entre os limites do sigilo (seção 3);
  - o projeto não atinge o tamanho mínimo;
  - num indicador de intervalo (C4, Plansab), a largura do intervalo passa de m;
  - na água, a classe muda entre a regra principal e a sensibilidade (a), com chuva adequada. Esse caso entra como marcação própria, sem tirar o projeto da regra principal.

**Incerteza.** O Censo é universo, sem erro amostral. A incerteza vem de três fontes:

- a atribuição: carência suposta uniforme no setor e endereços com coordenada aproximada;
- o sigilo;
- a falta de cruzamento entre as perguntas, nos indicadores de intervalo.

As três são tratadas pelos limites e pelas sensibilidades, não por intervalos de confiança por projeto. Nas comparações entre grupos de projetos, os intervalos são de bootstrap, com reamostragem por município e 2.000 repetições. Como sensibilidade, a reamostragem é por componente conexa (projetos que dividem setor ficam na mesma componente), pela lista do Artigo 3 (v0.5.1).

**Sem ordenação.** O artigo não publica lista ordenada de projetos (MOGSTAD et al., 2024). Os resultados por projeto vão para o Artigo 3 e para a base.

## 8. Testes

**O v0.2 testa duas hipóteses, H1 e H2, depois da análise de cobertura.** Pela S1 (15/10), a H3 virou um conjunto de variáveis de controle e a H4 virou premissa metodológica. Nos testes, o único indicador de água é o corte principal pela fonte (seção 6).

### 8.1 Análise de cobertura, antes das hipóteses

- **Comparação:** projetos da relação de 06/03/2026 com e sem perímetro público. As variáveis são ano de criação, UF, Superintendência, capacidade, área, fase e forma de obtenção. A medida é a diferença padronizada, e o desequilíbrio fica marcado acima de 0,1. Além disso, uma regressão logística descritiva de “tem perímetro”.
- **Teste das agrovilas (decisão 2):** conta os setores de agrovila sem nenhum endereço dentro de perímetro público. O resultado sai por região. Resultado (cálculo do Pedro, 12/11, com a camada de perímetros de 06/10/2026): 535 dos 2.085 setores de agrovila (25,7%) não têm endereço dentro de perímetro público, 399 deles no Nordeste (24,7% da região) e 76 no Norte (27,4%). O teste não separa três casos: projeto sem perímetro, perímetro deslocado e núcleo da agrovila construído fora do polígono. O resultado entra no limite da cobertura (seção 11).
- **Hipótese:** projetos sem perímetro estão em fases anteriores ou entre os projetos antigos consolidados por prazo (v0.3, 28/10). O perímetro georreferenciado e certificado é requisito da consolidação por ato administrativo (IN 106/2021, art. 8º, II), mas o caput do art. 8º ressalva a consolidação por prazo do art. 7º, que não o exige. A fase 07 é “Assentamento Consolidado” (seção 2); a fase 10 segue pendente. A análise de 06/11 é compatível com a versão refinada: entre os 293 projetos sem perímetro do universo principal pesam a fase 03 e também a fase 07 e os grandes projetos antigos do Norte e do Centro-Oeste (seção 11).
- **Consequência:** os resultados valem para os projetos com perímetro, e a seção de limites diz em que direção a cobertura pode enviesá-los.
- **Mineração (v0.3, 29/10):** marcar, só de forma descritiva, os projetos cujo perímetro se sobrepõe a processos minerários em fase de concessão de lavra na camada SIGMINE da ANM, e reportar a proporção por região. A marcação não entra nos testes. **[confirmar com o Pedro e o Lucas]** a fase do processo usada e se a sobreposição mínima é medida por área ou por endereços.

### 8.2 H1, co-ocorrência das carências

- **Carência alta no item:** p(j, k) ≥ 50%. Sensibilidade com 33% e 66%.
- **Teste por par de itens:** a proporção de projetos com carência alta nos dois itens é comparada com a esperada sob independência. As medidas são o coeficiente phi, o teste exato de Fisher e a correlação de Spearman entre as proporções.
- **Comparação com o entorno:** o mesmo teste é repetido no entorno.
- **Sustenta a H1:** phi positivo e significativo a 5% na maioria dos pares.
- **Leitura:** é associação entre projetos, não dentro dos domicílios.

### 8.3 H2, diferencial por item

- **Estatística:** mediana de D por item, com intervalo de 95% por bootstrap por município.
- **Sustenta a H2:** mediana de D maior que m em água e acesso, os itens do núcleo do INCRA, e com valor absoluto até m em esgoto e lixo.
- **Complemento:** distribuição das classes (pior, igual, melhor, indefinido) por item.
- **Fora da previsão:**
  - banheiro, reportado como exploratório por estar ligado ao crédito habitacional;
  - indicadores de apoio de água (B, C, C4, Plansab), reportados como descritivos.

### 8.4 Território e origem como controles (ex-H3)

Superintendência, grande região e forma de obtenção entram como variáveis de controle nas comparações entre grupos e nos perfis, não como hipótese. A correlação intraclasse e o I de Moran saem do conjunto de hipóteses.

**O I de Moran fica só como diagnóstico descritivo (v0.5.1)**, fora dos testes, na especificação do Pedro: vizinhança pelos 5 projetos mais próximos, pela distância entre os centroides dos perímetros; inferência por 999 permutações; repetição com um projeto por componente conexa, para retirar a semelhança criada pela atribuição por setor. O Artigo 3 entrega a lista de componentes.

Como 78% dos domicílios em agrovila estão no Nordeste, qualquer resultado por agrovila é lido dentro da região.

### 8.5 Tempo e consolidação como premissa (ex-H4)

Pela Lei 8.629/1993, art. 17, § 6º, o PA com 15 anos de implantação é considerado consolidado, salvo decisão fundamentada do INCRA, e os que tinham 15 anos de criação em 1º/06/2017 deveriam estar consolidados em até três anos (§ 7º). A consolidação encerra os investimentos do INCRA em infraestrutura (IN 106/2021, art. 2º e art. 8º, § 1º), que passam a ser prioridade dos entes federativos competentes (art. 8º, § 4º). A IN 106 revogou os arts. 88 e 89 da IN 99/2019 (art. 20) e, na consolidação por ato administrativo, tirou a moradia dos requisitos (art. 8º, V). Isso entra como premissa e tema de discussão, sem teste formal.

A faixa de idade e a fase do SIPRA aparecem só de forma descritiva. O Censo 2010 e o Censo Agropecuário 2017 servem apenas de contexto na discussão.

**Fase por idade (v0.3).** Tabela descritiva da fase do SIPRA por faixa de idade em 31/07/2022. Pela regra de prazo, os projetos com 15 anos ou mais deveriam estar na fase 07. A proporção fora da fase 07 nessa faixa mostra quanto da consolidação por prazo foi registrada no SIPRA. Não usa carência nem diferencial.

## 9. Quadro 2 e perfis

**Três resultados refutam a tese.** Os três são publicados se ocorrerem. O critério territorial do v0.1 saiu junto com a H3 (S1).

**Quadro 2.** Resultados que refutam a tese.

| Resultado | Critério operacional |
| --- | --- |
| Diferença perto de zero em todos os itens (continuidade plena) | Mediana de D com valor absoluto até m em água, esgoto, lixo e acesso |
| Diferença positiva e parecida em todos os itens (desvantagem geral) | Mediana de D maior que m nos quatro itens, e diferença entre as medianas do núcleo (água, acesso) e de fora (esgoto, lixo) menor que m/2 |
| Resultado muda de sinal com pequenas mudanças | O sinal da mediana de D muda em dois ou mais itens entre: as definições de entorno; a regra principal e a pureza ≥ 0,75; ou, só na água, a regra principal e a sensibilidade com chuva adequada. A mediana igual a zero não tem sinal (desvio de 16/12, seção 13) |

**Perfis.** São o cruzamento, por item, da carência absoluta com a classe do diferencial.

|  | Pior que o entorno | Igual | Melhor |
| --- | --- | --- | --- |
| Carência alta (≥ 50%) | Passivo do assentamento | Carência rural compartilhada | Vantagem relativa |
| Carência baixa (< 50%) | Desvantagem com carência baixa | Sem carência relevante | Vantagem relativa |

A tipologia por agrupamento entra depois, como análise complementar com teste de estabilidade (VON LUXBURG, 2010). Superintendência, região e forma de obtenção descrevem os perfis, como controles.

## 10. Sensibilidades previstas

**Cada sensibilidade muda uma regra de cada vez, com as demais na regra principal.** As de água são novas no v0.2.

| Dimensão | Regra principal | Alternativas |
| --- | --- | --- |
| Universo | Lista do Artigo 3 com criação até 31/07/2022 (v0.5) | Com Reconhecimento (apêndice); sem forma em branco; universo inteiro do Artigo 3, sem o corte de data; sem a forma SPU (v0.5.1) |
| Entorno | Rural do município, ponderado pela forma de ocupação (seção 4, v0.5.1) | Fronteira direta; entorno puro; rural do município sem ponderação; sem setores a menos de 5 km de área urbana (adiada); anel de 2, 5 e 10 km; região imediata; na Amazônia Legal, entorno em gleba pública federal e fora dela (seção 4) |
| Contaminação | Todos os projetos | Pureza ≥ 0,5, 0,75 e 0,9; projetos com agrovila |
| Sigilo | Recuperação exata; o resto em 1,5 | Limites 1 e 2 |
| Coordenadas | Todos os níveis | Só os níveis 1 a 3 |
| Margem | 10 pontos | 5 e 15 pontos |
| Carência alta | 50% | 33% e 66% |
| Água: chuva | Carência | Adequada (apêndice) |
| Água: poço raso e nascente | Adequados | Estrito (carência); ponto médio do JMP (metade) |
| Água: canalização | Não entra | Plansab, fonte + não encanada, como intervalo |
| Esgoto, banheiro, lixo | Quadro 1, regra principal | Quadro 1, sensibilidades |
| Acesso | 5 km | 2 e 10 km; distância contínua |
| Bootstrap | Reamostragem por município | Reamostragem por componente conexa (v0.5.1) |

## 11. Limites e o que o artigo não faz

**O artigo descreve carências e diferenças. Não estima efeito causal, não ordena projetos e não usa microdados sob sigilo nem dados nominais.**

Limites a declarar:

- **O setor mistura assentados e vizinhos.** A carência é suposta uniforme dentro do setor, e a contaminação puxa o diferencial para zero.
- **A cobertura é parcial.** Os projetos sem perímetro público ficam de fora. No universo principal do v0.5, a cobertura é de 95,8% dos projetos e 92,8% das famílias (seção 8.1, refeita em 10/11/2026; no universo do v0.4, 95,9% e 93,0%); os 81% da v0.1-dados contam a relação inteira. Faltam mais projetos grandes, do Norte e do Centro-Oeste, de Arrecadação e da fase 03. Se esses projetos tiverem mais carência, o diagnóstico dessas regiões sai otimista; essa direção não foi testada. Por isso, cada resultado regional sai ao lado da cobertura da região, em projetos e em famílias. Além disso, um quarto dos setores de agrovila (535 de 2.085) está fora de qualquer perímetro público (seção 8.1).
- **O Censo mede a forma principal de abastecimento,** não a água de beber, a intermitência nem a qualidade. Em Martins (RN), a água de beber vem mais do garrafão do que da rede.
- **A “rede geral” pode ser sistema de associação sem tratamento** (Manual de Entrevista CD-1.04). Isso pode favorecer o assentamento no diferencial.
- **A água da produção não aparece no Censo.**
- **Quem mora em barraca de lona** (domicílio improvisado tipo 051, caso de acampamento) não responde ao bloco de água.
- **As agrovilas super-representam o Nordeste.** Reúnem 78% dos domicílios em agrovila, contra 34% das famílias assentadas. O Norte, com 41% das famílias, quase não tem agrovila.
- **Fontes de datas diferentes,** de 2017 a 2026.
- **O perímetro pode abrigar quem não é assentado.** Em projetos antigos há lotes vendidos e ocupados informalmente por quem não está na relação de beneficiários e imóveis maiores de não assentados (TERENCE, 2022, p. 118-124). O CNEFE mede quem mora no perímetro, não quem foi homologado. O peso disso é menor nos domicílios que na área: em Novo Repartimento (PA), os imóveis com mais de 4 MF no CAR dentro dos projetos são 2,7% dos imóveis e 24% da área declarada (TERENCE, 2022, p. 122-123); em Lindoeste/Sudoeste (São Félix do Xingu, PA), 28 de 943 lotes fiscalizados estavam reconcentrados em 2011 (TERENCE, 2018, p. 132). Como a ponderação é por endereço, a concentração pesa pouco na carência do projeto. A falta de infraestrutura barateia o lote e pode alimentar a sua venda, relação que o artigo não testa.
- **A idade vem da data de criação,** não da implantação que a lei usa para a consolidação por prazo (seção 2).
- **Serviços municipais não são medidos** (escola, saúde, transporte). A Pesquisa Urbanística do Entorno do IBGE só cobre setores urbanizados e não mede água. Por isso entra, no máximo, como contexto do item Acesso nas agrovilas consolidadas.
- **Mineração.** Processos minerários sobre projetos podem retirar famílias ou mudar quem mora no perímetro (TERENCE, 2018, cap. 7 e 8). Só marcação descritiva (seção 8.1).
- **Não houve validação em campo.** O prazo do projeto não permite visitar assentamentos e entornos. A atribuição dos setores, a ocupação dos lotes e a percepção das famílias ficam sem conferência local, e a validação de campo numa amostra de projetos, com as famílias e as associações, fica como agenda para trabalhos posteriores.

## 12. Decisões pendentes antes do registro

**Restam seis pontos, com o Lucas, o Pedro e o INCRA.** No v0.5.1 (17/11) fecharam o corte comum com o Artigo 3, o entorno, os critérios de carência de esgoto e o I de Moran (seções 4, 6 e 8.4). No v0.5.5 (16/12) fechou a aprovação dos limiares (m, 50%, pureza 0,75, 10 e 30 domicílios, 5 km): parecer favorável do Pedro na #11 (12/11) e concordância do Daniel.

| Decisão | Com quem | Seção |
| --- | --- | --- |
| Mapeamento V00xxx na v0.1-dados, regra de recuperação do “x” e leitura correta das colunas do SIPRA | Lucas (BD-02) | 2, 3, 6 |
| Conferir na Tabela 6804 se a rede chega sempre encanada nos municípios do estudo | Lucas | 6 |
| Significado da fase 10 do SIPRA (a fase 07 ficou definida pela legenda de 2010, seção 2) | Rafael (INCRA) | 8.1, 8.5 |
| O que registra a forma “Em Obtenção – T.Coop.Tec. SPU” | INCRA | 2 |

**Acréscimos de 29/10 (v0.3), com o Pedro e o Lucas:** a camada de glebas públicas federais e a regra de corte da sensibilidade amazônica (seções 4 e 10); a fase do processo minerário e a regra de sobreposição na SIGMINE (seção 8.1).

Do v0.1 também seguem pendentes a distância à sede municipal no acesso e a camada pública de projetos estaduais de SP.

## 13. Registro de desvios

**Dois cálculos nacionais de proporções de água por setor foram feitos antes do registro.** Isso contraria a regra 1.2 do v0.1. Nenhum dos dois foi por projeto nem calculou diferencial, e os dois orientaram decisões do corte.

| Data | O que foi feito | Regra afetada | Uso na decisão | Antes ou depois de ver resultado |
| --- | --- | --- | --- | --- |
| 27/10/2026 | Proporções nacionais de água por setor: classes A, B e C e fontes. Comparação entre agrovila (tipo 8), rural, aglomerado e disperso, por região | 1.2 | Decisão 1: classe B registrada como achado exploratório (13,2% na agrovila contra 11,3% nos povoados); comparação pela mesma forma de ocupação (seção 4) | Depois de ver resultados nacionais por setor |
| 28/10/2026 | Largura dos intervalos de C4 e do Plansab, com proporções nacionais de carência por setor, a pedido do Rafael | 1.2 | Decisão 4: Plansab só na versão “fonte + não encanada”; a versão com “só no terreno” foi descartada | Depois de ver resultados nacionais por setor |
| 05/11/2026 | Revisão de texto depois do registro do v0.2 (commit 31f3f7e), registrada como v0.2.1: parágrafo “Não é imputação” (seção 3); alternativa do “entorno puro” (seção 4); nota sobre a fala da S1 (seção 6); nono pendente (seção 12) | Nenhuma; corte e testes inalterados | Nenhum; esclarecimentos e um pendente a mais para decidir com o grupo | Sem cálculo novo |
| 06/11/2026 | Análise de cobertura da seção 8.1 (comparação com e sem perímetro); seção 11 atualizada com o resultado: 95,9% dos projetos e 93,0% das famílias no universo principal, direção possível do viés e cobertura por região ao lado de cada resultado regional. Registrada como v0.2.2 | Nenhuma; corte e testes inalterados | Nenhum na decisão; acrescenta uma regra de apresentação dos resultados regionais | Depois de ver a cobertura; antes de qualquer resultado de água |
| 09/11/2026 | Fusão no v0.4 do v0.3 (Drive, 28 e 29/10), feito em paralelo ao v0.2.1 e ao v0.2.2 e não registrado no repositório: fase 07 pela legenda de 2010, SIPRA como registro administrativo, implantação e criação, glebas federais na Amazônia, hipótese de cobertura refinada, mineração, remissões corrigidas à IN 106, fase por idade, quatro limites e dois pendentes. A hipótese refinada da 8.1 é de 28/10, anterior à análise de cobertura de 06/11 | Nenhuma; corte e testes inalterados | Nenhum; acrescenta uma sensibilidade de entorno, uma marcação descritiva, uma tabela descritiva e limites | Sem cálculo novo |
| 10/11/2026 | Universo alinhado ao do Artigo 3 (v0.5): entram as “outras formas” e “Em Obtenção – T.Coop.Tec. SPU”; lista de modalidades do Artigo 3; mínimo de 10 domicílios do CNEFE no universo; fora o reconhecimento “tão-somente” PRONAF. Fica o corte de criação até 31/07/2022. Motivo: os dois artigos montaram bases separadas, com universos de 6.846 (Artigo 2, com perímetro) e 7.134 projetos (Artigo 3, depois da correção de 06/11) | Seção 2 (universo); seção 10 (sensibilidade de universo) | Fecha as pendências das “outras formas” e do filtro de modalidade | Depois da F3 rodada com a base provisória; a regra vem do Artigo 3 (portão 1, 04/11), e não foi escolhida pelos resultados do Artigo 2. Os resultados da F3 são refeitos no universo novo, e os do universo antigo ficam como sensibilidade |
| 10/11/2026 | F3 refeita no universo do v0.5 (7.132 projetos), com a correção da atribuição dos endereços do CNEFE com código de setor fora da malha de 2022 (seção 3). A rodada de 09/11 descartava esses endereços, e 527 projetos ficavam sem nenhum | Seção 3 (setor do endereço); nenhum corte, limiar ou teste | Nenhum na decisão: a regra só conserta a contagem, que passa a bater com a do Artigo 3 em 97% dos projetos. Os resultados de 09/11 ficam substituídos; o universo do v0.4 fica como sensibilidade | Depois de ver os resultados de 09/11 |
| 17/11/2026 | v0.5.1: entorno principal no rural do município, ponderado pela forma de ocupação, com a(j) = fração dos endereços fora de CD_SIT 8 (texto alinhado ao código da F3, sem nova rodada) e as demais versões como sensibilidade; corte comum com o Artigo 3; esgoto relatado lado a lado; fase 07 definida pela titulação; resultado das agrovilas; forma SPU descrita, com sensibilidade sem ela; I de Moran como diagnóstico; bootstrap por município, com componente como sensibilidade | Seções 2, 4, 6, 7, 8.1, 8.4, 10 e 12 | O entorno muda o resultado: no lixo, a mediana do diferencial vai de 0 (fronteira direta) a 17,7 (região imediata). A escolha segue a cobertura, não o resultado; todas as versões foram olhadas e são relatadas | Depois de ver a F3 (commit f6964b8) |
| 21/11/2026 | v0.5.2: malha de setores trocada pela do `MANIFESTO` da v0.1-dados (SHA-256 `7709750446c5…`, fixada para a equipe na #11 em 18/11), no lugar da malha com atributos do FTP do IBGE (`7b961b05…`). As duas têm os mesmos setores, geometrias, CD_SIT, CD_TIPO e CD_RGI, salvo 2 pseudo-setores de lagoa do RS com campos vazios, agora tratados como 0 nos passos 4 e 5 (`fillna`); data do `resumo.json` passada como argumento, sem leitura do relógio; nova sensibilidade com cada endereço no setor da coordenada, como no Artigo 3 (`f3_07`), valendo para o peso setor → projeto, a condição sem endereço em perímetro e a(j) | Seções 3 e 10 (fonte da malha e sensibilidades) | Nenhum: as saídas da regra principal ficaram idênticas byte a byte às de 17/11, exceto a data do `resumo.json`. Pela coordenada, a mediana de D fica em −0,4, 3,2 e 6,5 (principal: −0,4, 3,2 e 6,4; IC do lixo por município 5,6 a 7,4) e a leitura de H1, H2 e Quadro 2 não muda. Fronteira direta sem piso: 3.378 pelo código, 3.356 pela coordenada, 3.350 no Artigo 3 | Depois de ver a F3 de 17/11 (commits 3385a29, f0ad15a e 9b3dd3c) |
| 23/11/2026 | v0.5.3, depois da conferência da fronteira direta com o Artigo 3 na #11: (1) cada setor entra uma vez (`drop_duplicates` no passo 4); a malha guarda 914 setores em mais de uma feição, e a carência deles entrava repetida uma vez por parte no projeto (183 projetos do universo; no PA0583000, 2.995 endereços contados contra 653) e no entorno, o mesmo erro corrigido no Artigo 3 pelo PR #104; (2) a condição sem endereço em perímetro passa a olhar todos os perímetros válidos (8.096), e não só os de projetos da relação (8.090); (3) fronteira direta só com setor que tem domicílio do CNEFE (`dom_setor > 0`), como no Artigo 3; (4) componentes do bootstrap só com projetos da relação; (5) correspondência dos universos e diagnóstico da regra de endereço com o recorte do Artigo 3 de 12/11 (commit 764a119). A regra principal de endereço segue pelo código do CNEFE, com a coordenada como sensibilidade | Seções 3, 4 e 10 | Nenhum na decisão. A mediana de D passa de −0,4, 3,2 e 6,4 para −0,3, 3,4 e 6,4 (IC 95% por município: −0,45 a −0,17, 2,66 a 4,38 e 5,55 a 7,40); a correção (1) responde por quase toda a mudança. A leitura de H1, H2 e Quadro 2 não muda: continuidade plena nos três itens testados, sem desvantagem geral e sem troca de sinal. Fronteira direta sem piso: 3.376 pelo código, 3.349 pela coordenada, 3.350 no Artigo 3; sobram PA0345000 e TO0071000 (linha do perímetro simplificada a 20 m no Artigo 3) e MG0147000 (endereço fora de todo polígono de setor) | Depois de ver a F3 de 21/11; a rodada de 21/11 foi reproduzida byte a byte antes da correção |
| 24/11/2026 | v0.5.4, acesso (seção 6, Quadro 1). O protocolo dizia “via de tráfego permanente”, com CNEFE, SNV e OpenStreetMap, mas não fixava a versão do OSM nem as classes de via. Na rodada de 24/11 (`f3_08_acesso.py`): (1) SNV do DNIT da v0.1-dados (`dnit_snv__snv_202607A.parquet`), sem os trechos planejados (PLA), as travessias (TRV) e as obras de implantação (EOI); (2) OpenStreetMap de 23/11/2026, de download.openstreetmap.fr, em 21 recortes (Norte inteiro e as outras 20 UFs), conferidos pelo MD5 do servidor (`osm_md5.txt`), no lugar do `osm__brazil-latest.osm.pbf` da v0.1-dados, que não pôde ser levado ao ambiente de cálculo; (3) vias do OSM com highway motorway, trunk, primary, secondary, tertiary (e os _link), unclassified, residential e living_street; highway=track só como sensibilidade nova; (4) distância do ponto do endereço à via mais próxima, em EPSG 5880, em qualquer UF, até 50 km; (5) entorno pela regra principal da seção 4, com os endereços do CNEFE no lugar dos domicílios do Censo (abaixo de 30 endereços no município, a Região Geográfica Imediata); projeto com ao menos 10 endereços | Seção 6 (Quadro 1, acesso) | Nenhum na decisão. Mediana de D 0,0 (IC 95% 0,0 a 0,0; 315 piores, 6.536 iguais e 281 melhores em 7.132 projetos); 2 km −0,2; 10 km 0,0; com track 0,0. Com o acesso, o Quadro 2 dá continuidade plena nos quatro itens. A leitura do acesso é provisória: as escolhas (1) a (4) dependem da validação do Pedro e do Lucas, e a medida quase não discrimina (mediana de p e de e igual a 0,0; em 92% dos projetos nenhum endereço passa de 5 km) nem mede a trafegabilidade na chuva | As classes de via estavam no script antes da rodada com o OSM (commit 7c7040b, 23/11, testado só com o SNV); a fonte do OSM mudou depois desse commit, por falta de acesso ao arquivo da release; registro feito depois de ver o resultado de 24/11 |
| 16/12/2026 | v0.5.5, Quadro 2 (seção 9). O critério da instabilidade (“o sinal da mediana de D muda em dois ou mais itens”) não dizia como tratar a mediana nula. Fica fixado que a mediana igual a zero não tem sinal: há troca de sinal quando a mediana passa de positiva a negativa, ou o inverso, entre as versões comparadas. Essa leitura já estava no registro de 23/11 (“sem troca de sinal”), sem regra escrita. Conferência na F3 refeita do passo 0 ao 5 em 16/12, com saídas idênticas byte a byte às da main (`f3_12b_zeros_vizinhanca.py`, `zeros_vizinhanca_imediata.csv`): na vizinhança imediata, as medianas de água, esgoto e lixo são zeros exatos; D = 0 em 9,7%, 9,8% e 8,4% dos projetos, todos com carência nula ou total dos dois lados (água: 263 nulos e 7 totais; esgoto: 273 totais; lixo: 233 totais e 1 nulo). No anel de 2 km, a mediana do esgoto é +0,05, e não zero. | Seção 9 (Quadro 2, instabilidade) | Decide o terceiro resultado do Quadro 2. Com o zero sem sinal, nenhum item troca de sinal e a instabilidade não ocorre. Com o zero como sinal próprio, ela ocorreria na água, no esgoto e no lixo: zero na vizinhança imediata contra mediana negativa na água e positiva no esgoto e no lixo no entorno principal. O artigo relata as duas leituras | Depois de ver os resultados: o zero da fronteira direta no lixo é conhecido desde 17/11. Regra escrita a partir do parecer do Pedro sobre a versão RESR do artigo (15/12) |

O teste da recuperação do “x” (28/10) não é desvio: olhou só a estrutura das variáveis. A tabulação regional da relação de projetos do SIPRA (28/10) também não é, porque descreve o universo e não mede carência. A revisão normativa do v0.3 (28/10) e os acréscimos de 29/10 também não são: conferiram textos legais e a legenda de fases do SIPRA, sem cálculo.

O corte principal pela fonte (decisão 1) e a regra da chuva e da zona cinzenta (decisão 1b) têm base conceitual anterior aos cálculos: a nota conceitual de 25/10. A classe B não pode ser confirmada com as agrovilas (seção 5).

Novos desvios, depois do registro, entram nesta tabela com data, regra alterada e motivo.

## 14. Referências

ANM (AGÊNCIA NACIONAL DE MINERAÇÃO). Sistema de Informações Geográficas da Mineração (SIGMINE). **[conferir URL e data de acesso]**

BAIN, R. et al. Global assessment of exposure to faecal contamination through drinking water based on a systematic review. *Tropical Medicine and International Health*, v. 19, n. 8, p. 917-927, 2014. Disponível em: https://ueaeprints.uea.ac.uk/id/eprint/51913/1/Bain_2014_Exposure_to_faecal_contamination.pdf.

BRASIL. Decreto nº 9.606, de 10 de dezembro de 2018 (Programa Cisternas).

BRASIL. Lei nº 8.629, de 25 de fevereiro de 1993. Art. 17, inciso V (incluído pela MP nº 2.183-56/2001) e §§ 6º e 7º (incluídos pela Lei nº 13.465/2017). Disponível em: https://www.planalto.gov.br/ccivil_03/leis/l8629.htm. Acesso em: 28 out. 2026.

BRASIL. Ministério das Cidades. *Plano Nacional de Saneamento Básico (Plansab)*. Revisão de 2019, Tabela 4.1.

BUAINAIN, A. M.; SILVEIRA, J. M. da. Radiografia da reforma agrária: notas metodológicas. In: FRANÇA, C. G. de; SPAROVEK, G. (coord.). *Assentamentos em debate*. Brasília: NEAD/MDA, 2005. p. 89-112.

FUNASA. *Programa Nacional de Saneamento Rural (PNSR)*. Brasília: Funasa, 2019.

GOMES, U. A. F.; HELLER, L. Acesso à água proporcionado pelo Programa de Formação e Mobilização Social para Convivência com o Semiárido: Um Milhão de Cisternas Rurais. *Engenharia Sanitária e Ambiental*, v. 21, n. 3, p. 623-633, 2016. Disponível em: https://www.arca.fiocruz.br/handle/icict/53990.

IBGE. *Censo Demográfico 2022: Manual de Entrevista CD-1.04* (v. 05/2022) e *Manual do Recenseador CD-1.09*, com erratas de 25/04/2022 e 07/07/2022. Disponível em: https://censo2022.ibge.gov.br/component/rsfiles/files.html?folder=censo2021%252Fmanuais&Itemid=7545. Acesso em: 27 out. 2026.

IBGE. *Censo Demográfico 2022: questionário básico* (versão de 06/09/2022). Disponível em: https://censo2022.ibge.gov.br/np_download/censo2022/questionario_basico_completo_CD2022_atualizado_20220906.pdf. Acesso em: 27 out. 2026.

IBGE. *Censo Demográfico 2022: características dos domicílios, resultados do universo*. Rio de Janeiro: IBGE, 2024. Disponível em: https://biblioteca.ibge.gov.br/visualizacao/periodicos/3106/cd_2022_domicilios.pdf.

IBGE. *Censo Demográfico 2022: agregados por setores censitários* (nota metodológica) e dicionário de dados de 20/05/2026. Disponíveis em: https://www.ibge.gov.br/biblioteca/visualizacao/livros/liv102136.pdf e https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/.

IBGE. SIDRA, Tabelas 6803, 6804 e 6894. Disponível em: https://sidra.ibge.gov.br/pesquisa/censo-demografico/demografico-2022/universo-caracteristicas-dos-domicilios.

INCRA. Acervo Fundiário: glebas públicas federais. Disponível em: https://acervofundiario.incra.gov.br. **[conferir camada e data de acesso]**

INCRA. Instruções Normativas nº 99/2019 (arts. 88 e 89, revogados), 106/2021, 138/2023, 139/2023 e 149/2025. IN 106/2021 disponível em: https://in.gov.br/en/web/dou/-/instrucao-normativa-n-106-de-18-de-outubro-de-2021-353951327. Acesso em: 28 out. 2026.

INCRA. Relação de projetos de reforma agrária (SIPRA, Relatório 227, 06/03/2026) e dicionário de dados. Disponível em: https://www.gov.br/incra/pt-br/assuntos/reforma-agraria/assentamentos-relacao-de-projetos.

INCRA. *Projetos de reforma agrária conforme fases de implementação* (SIPRA, Relatório 0227, 29/06/2010). Legenda das fases 00 a 07. **[incluir link ou cópia no Drive]**

MOGSTAD, M.; ROMANO, J. P.; SHAIKH, A. M.; WILHELM, D. Inference for ranks with applications to mobility across neighbourhoods and academic achievement across countries. *Review of Economic Studies*, v. 91, n. 1, p. 476-518, 2024.

REITER, D.; JEHLING, M.; HECHT, R. Benefits of using address-based dasymetric mapping in micro-level census disaggregation. *AGILE: GIScience Series*, v. 4, 38, 2023.

SCALIZE, P. S. et al. Avaliação da qualidade da água de abastecimento no assentamento de Canudos (GO), 2014. **[conferir referência completa; citado via Drun (2022)]**

SENNA, D. A.; PEREIRA, L. P.; REZENDE, S. Desafios para a expansão do saneamento rural. 2023. **[conferir referência completa na nota conceitual]**

SILVA, J. D. da et al. Qualidade da água para consumo nos assentamentos da microrregião de Patos (PB). Disponível em: https://transforma.fbb.org.br/storage/socialtecnologies/242/files/Artigo%20Qualidade%20da%20Agua%20para%20consumo%20nos%20assentamentos.pdf. **[conferir ano e veículo]**

TERENCE, M. F. *A acumulação capitalista entre o sangue e a imundice*: processos de privatização de terras públicas federais no Sudeste Paraense. 2018. 401 f. Tese (Doutorado em Geografia Humana) – Faculdade de Filosofia, Letras e Ciências Humanas, Universidade de São Paulo, São Paulo, 2018.

TERENCE, M. F. Pós-reforma agrária: a quem pertencem os projetos de assentamento do INCRA? *Revista da ANPEGE*, v. 18, n. 35, p. 113-132, 2022. DOI: 10.5418/ra2022.v18i35.14982.

VON LUXBURG, U. Clustering stability: an overview. *Foundations and Trends in Machine Learning*, v. 2, n. 3, p. 235-274, 2010.
