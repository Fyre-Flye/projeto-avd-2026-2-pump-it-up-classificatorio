# Roteiro da Apresentação em Vídeo (entrega 03/12/2026, 12h30)

**Disciplina:** Análise e Visualização de Dados (AVD 2026.2, CESAR School)  
**Formato:** vídeo de **15 a 30 minutos**, enviado como link do YouTube na atividade "Apresentação - Vídeo" (basta um integrante enviar).  
**Deck:** `docs/APRESENTACAO_AVD_G6.pdf` (**32 slides**, 16:9, um gráfico por slide). Os slides trazem só o essencial; o detalhe fica na fala abaixo.  
**Apresentador:** Gustavo apresenta as duas partes. Se o Arthur e o João Vitor mandarem os trechos deles a tempo, o bloco 1 pode ser trocado pelos clipes deles sem mexer no resto.

---

## Blocos de gravação

Gravar em blocos curtos facilita refazer só o trecho que der errado. No fim, juntar na ordem:

| Bloco | Slides | Conteúdo | Tempo |
| --- | --- | --- | --- |
| 1 | 1 a 13 | Capa e Parte Comum: Wine Quality, padronização, escolha de k, as duas passadas, mapeamento, matrizes e discussão | ~11:30 |
| 2 | 14 a 29 | Parte Específica: problema, dataset, dificuldades, faltantes, outliers, exploratórias, Big Idea, explanatórias e classificador | ~12:00 |
| 3 | 30 | Dashboard (gravando a tela do app) | ~2:30 |
| 4 | 31 e 32 | Conclusões e limitações | ~1:30 |

**Total previsto:** cerca de 27 minutos. O mínimo é 15 e o máximo 30. Se estourar, encurte o dashboard (bloco 3) primeiro.

**Pontos que a professora exigiu e onde estão:**

| Pedido | Slide |
| --- | --- |
| EDA, em especial outliers e valores faltantes | 4 (Wine), 18 e 19 (faltantes Pump it Up), 20 (outliers Pump it Up) |
| Big Idea e qual exploratória originou cada explanatória | 25 (Big Idea), 26, 27 e 28 (origem escrita abaixo do título) |
| Como foi feito o mapeamento cluster → classe | 9 |
| Escolha dos valores de k | 6 |
| Parte 2: explicar o dataset e as dificuldades | 16 e 17 |
| Agrupamento na parte 2 | 16 (a parte 2 usa classificação, não agrupamento) |
| Duração de 15 a 30 minutos | Somar os blocos antes de juntar |

---

## Antes de gravar

1. Ler a seção **"Estudo rápido da Parte Comum"** logo abaixo (uns 10 minutos).
2. Abrir o PDF dos slides em tela cheia.
3. Subir o dashboard na raiz do repositório:
   ```powershell
   .venv\Scripts\streamlit.exe run src\parte_especifica\dashboard.py
   ```
   e clicar uma vez nas abas 3 e 4 antes de gravar, para o cache carregar.
4. Gravar a tela pelo OBS ou pelo Xbox Game Bar (Win + G), com o microfone mais limpo possível.
5. Começar e terminar cada bloco com 1 segundo de silêncio, para facilitar o corte.

---

## Estudo rápido da Parte Comum

O que precisa estar claro antes de apresentar os slides 2 a 13. Tudo vem dos notebooks `notebooks/parte_comum/eda.ipynb` e `kmeans_metricas.ipynb`.

**A ideia do experimento em uma frase:** pegar os 6.497 vinhos, esconder a nota, deixar o K-Means agrupar só pela química e depois ver se os grupos batem com as notas reais.

| Conceito | O que é | Como aparece no projeto |
| --- | --- | --- |
| **K-Means** | Algoritmo não supervisionado: escolhe k centros e coloca cada ponto no centro mais próximo (distância euclidiana), repetindo até estabilizar | Agrupa os vinhos sem ver a nota |
| **Não supervisionado** | O algoritmo não recebe o rótulo | `quality` fica fora do treino; se entrasse, seria vazamento de rótulo |
| **StandardScaler** | Transforma cada coluna para média 0 e desvio 1 | Sem ele, `total sulfur dioxide` (centenas) dominaria `density` (~0,99) e `chlorides` (milésimos) na distância |
| **`wine_type_red`** | O tipo virou 0/1 (1 = tinto) e também foi padronizado | Entra no K-Means; por isso os grupos separam tinto de branco mais do que notas |
| **Inércia (WCSS)** | Soma das distâncias ao quadrado de cada ponto até seu centro; menor = grupos mais apertados | Sempre cai quando k aumenta, então sozinha não prova que k maior é melhor |
| **Método do Cotovelo** | Rodar k = 2 a 10 e ver onde a inércia para de cair muito | Maior queda de k = 2 (56.403) para k = 3 (45.876, −18,7%); depois −10,2%, −6,6%, −5,5% → k = 3 |
| **Silhouette** | De −1 a +1: compara quão perto o ponto está do próprio grupo e do grupo vizinho; **maior é melhor** | 0,252 (k = 3) contra 0,182 (k = 7) |
| **Davies-Bouldin** | Razão entre a dispersão dentro dos grupos e a distância entre eles; **menor é melhor** | 1,420 (k = 3) contra 1,598 (k = 7) |
| **PCA 2D** | Projeção das 12 dimensões em 2, só para desenhar | Explica 52,8% da variância; serve para visualizar, não para treinar |
| **Mapeamento por maioria** | Cada cluster recebe a nota mais frequente entre os vinhos dele | Como 5 e 6 são 76,6% da base, todos os clusters viram nota 5 ou 6 |
| **"Acurácia" aqui** | É **coincidência** entre cluster rotulado e nota real, não acerto de previsão | 44,47% (k = 3) e 45,67% (k = 7); a nota 6 sozinha já é 43,65% |
| **Macro F1** | Média simples do F1 de cada nota, dando o mesmo peso a todas | 13,37% e 14,69%: baixo porque 5 das 7 notas ficam com F1 zero |
| **IQR (outliers)** | Fora de Q1 − 1,5·IQR ou Q3 + 1,5·IQR | Sinaliza, não apaga; no Wine nada foi removido |

**As decisões da Parte Comum (e o porquê):**
- **Nada foi removido.** Sem nulos, sem imputação. Duplicatas (1.177, 18,12%) e outliers ficaram, porque sem um identificador por amostra não dá para provar que são erro ou repetição.
- **Os 151 zeros de `citric acid` são medições reais**, não faltantes: vinho pode ter zero de ácido cítrico.
- **k = 3** pelo cotovelo; **k = 7** porque o enunciado pede k igual ao número de classes (notas 3 a 9).
- **Conclusão:** k = 3 forma grupos melhores; k = 7 quase não melhora a coincidência (+1,20 pp). As 7 notas não são 7 "ilhas" na química: a nota é ordinal, desbalanceada, e notas vizinhas têm química parecida.

**Se ficar em dúvida sobre uma variável:** `docs/GUIA_ARGUICAO_E_VARIAVEIS.pdf`, Parte 3 (as 13 colunas do Wine) e seção D da Parte 5 (perguntas sobre K-Means).

---

## BLOCO 1: Capa e Parte Comum (slides 1 a 13)

### Slide 1: Capa (~40 s)
- "Olá, professora. Eu sou o Gustavo Henrique Cruz de Oliveira, do Grupo 6, junto com Arthur Borges e João Vitor do Sacramento. Vou apresentar primeiro a Parte Comum, com o dataset *Wine Quality* e o K-Means, e depois a Parte Específica, sobre os pontos d'água da Tanzânia no dataset *Pump it Up*, com o nosso dashboard."

### Slide 2: Abertura da Parte Comum (~10 s)
- "Começando pela Parte Comum: qualidade de vinhos e K-Means."

### Slide 3: O dataset (~45 s)
- "Trabalhamos com a base combinada **Wine Quality** (UCI 186, Cortez et al., 2009): **6.497 vinhos e 13 colunas**: 11 atributos físico-químicos, o tipo (`wine_type`, 4.898 brancos e 1.599 tintos) e a nota `quality`, com **7 classes de 3 a 9**."
- "As notas 5 (32,9%) e 6 (43,7%) somam 76,6% da base; a nota 9 tem só 5 vinhos."

> **Para entender:** a nota é dada por avaliadores (sensorial). Os 11 atributos são medidas de laboratório: acidez fixa, volátil e cítrica, açúcar residual, cloretos, dióxido de enxofre livre e total, densidade, pH, sulfatos e álcool. O desbalanceamento das notas explica quase tudo o que acontece depois.

### Slide 4: Faltantes e outliers (~1 min)
- **Faltantes:** "Não há nenhum valor nulo. Os 151 zeros de `citric acid` são medições válidas, não faltantes; dá para ver no boxplot que o zero aparece nos dois tipos de vinho."
- **Outliers e duplicatas:** "Pelo critério IQR, os outliers mais frequentes estão em `citric acid` (7,83%), `volatile acidity` (5,80%) e `fixed acidity` (5,49%). Mantivemos esses valores, e também as 1.177 duplicatas (18,12%), porque não há identificador que prove que são repetição indevida."

> **Para entender:** outlier pelo IQR é só um valor longe do meio da distribuição, não necessariamente erro. O custo de manter tudo: o K-Means é sensível a valores extremos e as duplicatas pesam em dobro. Isso volta nas limitações (slide 32).

### Slide 5: Relações e padronização (~1 min)
- "O teor alcoólico é a variável mais associada à nota (+0,44); `density` (−0,31) e `volatile acidity` (−0,27) caem quando a nota sobe."
- **Padronização:** "Antes do K-Means aplicamos `StandardScaler` nas 11 numéricas e no indicador `wine_type_red`. O K-Means usa distância euclidiana, então `total sulfur dioxide`, que chega a centenas, dominaria `density` e `chlorides`, que estão em milésimos. A coluna `quality` fica fora do treino."

> **Para entender:** os números +0,44, −0,31 e −0,27 são correlações de Pearson com a nota. Mediana de álcool: 9,6 (nota 5), 10,5 (nota 6), 11,4 (nota 7). Álcool e densidade andam juntos (−0,69): mais álcool, vinho menos denso. Correlação não é causa.

### Slide 6: Escolha de k (~1 min)
- **Passada 1, k livre:** "Pelo Método do Cotovelo, de k = 2 a 10, a maior queda de inércia é de k = 2 (56.403) para **k = 3** (45.876, −18,7%), e depois as quedas diminuem. Por isso escolhemos **k = 3**."
- **Passada 2, k fixo:** "Na segunda passada fixamos **k = 7**, igual ao número de notas reais (3 a 9), como pede o enunciado."

> **Para entender:** a inércia sempre cai com mais grupos (no limite, um grupo por vinho dá inércia zero). O cotovelo procura o ponto em que adicionar um grupo para de valer a pena. Depois do k = 3 as quedas são −10,2%, −6,6% e −5,5%.

### Slide 7: Passada 1 (~40 s)
- "Com k = 3, os grupos aparecem bem separados na projeção PCA 2D, que explica 52,8% da variância. Inércia de 45.875,7, Silhouette de 0,252 e Davies-Bouldin de 1,420."

> **Para entender:** o gráfico é só uma "sombra" em 2D das 12 dimensões; o K-Means rodou nas 12. Silhouette: quanto maior, melhor. Davies-Bouldin: quanto menor, melhor.

### Slide 8: Passada 2 (~40 s)
- "Com k = 7, a inércia cai para 34.418,2, mas os grupos se sobrepõem: o Silhouette cai para 0,182 e o Davies-Bouldin piora para 1,598."
- **Opcional:** mostrar a Aba 4 do dashboard e apertar Play na animação Passada 1 → Passada 2.

> **Para entender:** é o exemplo prático de que inércia menor não significa agrupamento melhor. As duas métricas internas pioram com k = 7.

### Slide 9: Mapeamento cluster → nota (~1 min)
- "O K-Means não vê a nota. Depois do agrupamento, cada cluster recebe a **nota real mais frequente** entre os vinhos dele, a classe majoritária. Na Passada 1, os clusters 0 e 1 viraram nota 6 e o cluster 2 virou nota 5. Na Passada 2, os clusters 0, 1 e 5 viraram nota 5, e os clusters 2, 3, 4 e 6 viraram nota 6."
- "Como as notas 5 e 6 são 76,6% dos vinhos, elas dominam todos os clusters, e as notas 3, 4, 7, 8 e 9 ficam com precisão e recall de 0%."

> **Para entender:** o número do cluster (0, 1, 2...) não significa nada sozinho; é só um rótulo. O mapeamento é o que permite comparar com a nota real e montar a matriz de confusão.

### Slide 10: Matriz da Passada 1 (~40 s)
- "Com esse rótulo montamos a matriz de confusão. Na Passada 1 a coincidência é de **44,47%**, com Macro F1 de 13,37%. Importante: aqui a 'acurácia' mede a **coincidência** entre o cluster e a nota real, não o acerto de um modelo de previsão."

> **Para entender:** as linhas são as notas reais e as colunas, a nota atribuída ao cluster. Só aparecem colunas 5 e 6 preenchidas. As métricas são calculadas na própria base agrupada, sem conjunto de teste.

### Slide 11: Matriz da Passada 2 (~40 s)
- "Na Passada 2 a coincidência sobe para **45,67%**, um ganho de só +1,20 ponto percentual, com Macro F1 de 14,69%."
- **Passagem:** "Com essas métricas, dá para discutir qual passada fez mais sentido."

### Slide 12: Qual passada gerou grupos mais coerentes (~1 min 45 s)
- "A Passada 1, com k = 3, gera grupos mais coesos: Silhouette de **0,252** contra **0,182**, e Davies-Bouldin de **1,420** contra **1,598**. Forçar k = 7 aumentou a coincidência em só **+1,20 ponto percentual** (44,47% para 45,67%), pouco acima dos 43,65% que a nota 6 sozinha já representa."

> **Para entender:** o argumento dos 43,65% é o mais forte: se você chutasse "nota 6" para todos os vinhos, já acertaria 43,65%. Os dois K-Means ficam só um pouco acima disso.

### Slide 13: Granularidade das 7 notas e conclusão (~1 min 45 s)
- "A nota é ordinal e desbalanceada: as notas 5 e 6 concentram 76,6% dos vinhos, e vinhos de notas vizinhas, como 5, 6 e 7, têm química muito parecida. Além disso, incluir `wine_type_red` faz os centroides separarem tinto de branco mais do que notas."
- "Por isso, o K-Means encontra perfis físico-químicos, mas não substitui um classificador supervisionado para distinguir notas finas como 5, 6 e 7."
- **Passagem:** "Agora vamos para a Parte Específica."

> **Para entender:** "ordinal" quer dizer que as notas têm ordem (5 < 6 < 7), mas a distância entre elas não é uma fronteira química clara. Um teste que faltou fazer (fica para trabalhos futuros): rodar sem `wine_type_red` e sem as duplicatas.

---

## BLOCO 2: Parte Específica (slides 14 a 29)

### Slide 14: Abertura da Parte Específica (~10 s)
- "Na Parte Específica, o tema são os pontos d'água da Tanzânia."

### Slide 15: Problema, público-alvo e pergunta (~1 min)
- "Nosso público são os **gestores do Ministério de Águas da Tanzânia**, que precisam decidir onde priorizar manutenção. A pergunta de pesquisa é: quais características de um ponto d'água se associam ao seu estado operacional, e em que medida esses atributos permitem classificar bombas que precisam de reparo ou estão inoperantes."
- Apontar os cartões: 59.333 pontos na base limpa, 45,7% fora do ideal e 21 regiões.

### Slide 16: O dataset Pump it Up (~45 s)
- "O dataset vem da competição *Pump it Up*, da DrivenData, com dados da Taarifa e do Ministério da Água: **59.400 pontos d'água e 41 colunas**, com o alvo `status_group` em 3 classes desbalanceadas, e 99,95% dos registros entre 2011 e 2013."
- "Na parte 2 usamos classificação supervisionada, e não agrupamento."

### Slide 17: Dificuldades (~1 min 30 s)
- "A base deu trabalho em seis pontos. Primeiro, zeros que escondem faltantes: um terço de `population`, `construction_year` e `gps_height` era zero, e esses zeros não são medidas."
- "Segundo, nomes sem padrão: o mesmo instalador escrito de várias formas. Padronizar com `strip().lower()` ajudou só em parte: `installer` caiu de 2.145 para 1.935 categorias."
- "Terceiro, colunas redundantes: `recorded_by` tem um único valor, e `region_code` não bate com `region`. Ficamos com as versões mais gerais. Quarto, registros inconsistentes: 36 duplicadas ignorando o `id` e 9 idades negativas."
- "Quinto, alta cardinalidade em `lga`, `ward`, `funder` e `installer`, que inviabiliza o One-Hot; usamos Target Encoding só no treino. E sexto, a classe `functional needs repair` tem só 7,3% da base, e é a mais difícil de acertar."

### Slide 18: Valores faltantes e mecanismo MAR (~1 min)
- "Os zeros de `population` (36,0%), `construction_year` (34,9%) e `gps_height` (34,4%) aparecem juntos (0,91 a 0,93) e dependem da região: em `construction_year`, de 88,6% a 100% de zeros em 6 regiões, contra menos de 7,3% nas outras 15."
- "Como a ausência depende de uma variável observada, a região, é **MAR**, e não MCAR."

### Slide 19: Tratamento dos faltantes (~1 min)
- "Apagar essas linhas cortaria cerca de um terço da base e quase todas as linhas de 6 regiões. Então os zeros viraram NaN, ganharam flags `ausente_*` e foram imputados pela mediana em cascata `lga → region → basin`. Usamos cascata porque 4 regiões não têm nenhum ano válido, e todas as 9 bacias têm pelo menos 988 valores válidos. As categóricas vazias viraram 'desconhecido'."

### Slide 20: Outliers e limpeza (~1 min)
- "Separamos erro de valor extremo. Erros de domínio saíram ou foram corrigidos: as 9 idades negativas saíram junto com as 31 linhas de 2002 e 2004, 36 duplicadas foram removidas, e as 1.496 altitudes negativas do litoral viraram 0."
- "Valores extremos plausíveis ficaram: `amount_tsh` (18,8% pelo IQR) e `population` (7,4%). As árvores de decisão são robustas a outliers. A base limpa tem **59.333 linhas e 31 colunas**, sem nulos."

### Slide 21: Exploratória 1 (~40 s)
- "Quase metade da rede, 45,7%, está inoperante ou precisa de reparo. A classe `functional needs repair` tem só 7,3% (4.313 bombas), então olhar só a acurácia engana."

### Slide 22: Exploratória 2 (~40 s)
- "Nas categóricas, `quantity = dry` chega a 97% de inoperância, e `never pay` concentra 42,7% dos pontos, com 48% de falha contra 18% no pagamento anual."

### Slide 23: Exploratória 3 (~40 s)
- "No território, Iringa tem 19,5% de falhas e Arusha 26,3%, enquanto Lindi chega a 64,2%, Mtwara a 62,4% e Tabora a 54,4%."

### Slide 24: Exploratória 4 (~40 s)
- "No heatmap de `quantity` × `extraction_type_class`, o ponto seco derruba quase todas as tecnologias. Mas na coluna `enough` a falha muda muito conforme a tecnologia. É daí que nasce a primeira explanatória."

### Slide 25: Big Idea (~1 min)
- Ler a Big Idea: *"Os pontos d'água da Tanzânia falham principalmente quando há escassez de água, quando são mais antigos ou quando usam tecnologias motorizadas em vez de sistemas mais simples (como gravidade e bombas manuais), que se mantêm mais funcionais mesmo quando há água disponível."*
- "Cada parte vem da exploração: a escassez, das Exploratórias 2 e 4; a idade, dos boxplots por classe da EDA, que viraram a Explanatória 2A; a tecnologia, da Exploratória 4, que virou a Explanatória 1."

### Slide 26: Explanatória 1, tecnologia (~1 min)
- "Esta explanatória **nasce da Exploratória 4**: é o recorte só da coluna `enough`. Com água suficiente (33.150 pontos), `motorpump` falha 45,9%, cerca de 2,5 vezes mais que `gravity` (18,4%). `wind-powered` (44,1%) tem amostra pequena, de 59 pontos."

### Slide 27: Explanatória 2A, idade (~1 min)
- "Esta **nasce da análise relacional da EDA**, nos boxplots das quantitativas por classe: a idade separou as três classes, com medianas de 9, 14 e 18 anos, enquanto a população não separou (150 nas duas)."
- "Usando só os 38.674 pontos com ano de construção real, a falha sobe de 23,9% (0 a 5 anos) para 60,8% (mais de 30 anos). A ação sugerida é priorizar vistorias acima de 20 anos."

### Slide 28: Explanatória 2B, classificador (~1 min)
- "Esta **nasce da Exploratória 1**: como `functional needs repair` tem só 7,3%, a acurácia sozinha esconderia os erros, então mostramos precisão e recall por classe."
- "O Random Forest acerta bem `functional` e `non functional`, mas o recall de `functional needs repair` fica em 27,0%. À direita, os atributos mais importantes: `ward`, `quantity`, `funder`, `installer` e `lga`."

### Slide 29: Classificador (~1 min)
- "Treinamos uma Árvore de Decisão como baseline e um Random Forest com 200 árvores. Para evitar *data leakage*, voltamos os imputados a NaN antes do split estratificado 80/20, e a imputação e os encoders ficam dentro do `Pipeline`, aprendendo só com o treino."
- "O Random Forest chegou a 80,58% de acurácia e 67,64% de Macro F1, contra 75,33% e 62,82% da Árvore."

---

## BLOCO 3: Dashboard (slide 30)

### Slide 30: Dashboard (~2 min 30 s, gravando a tela do app)
1. Mostrar os KPIs, filtrar `Lindi` na barra lateral e clicar em "Limpar filtros".
2. Aba 2: comparador lado a lado (Iringa contra Lindi) e heatmap livre de duas variáveis.
3. Aba 3: sortear 3 bombas e abrir a trilha da Árvore de Decisão.
4. Aba 4: animação Passada 1 → Passada 2 do K-Means.

---

## BLOCO 4: Fechamento (slides 31 e 32)

### Slide 31: Conclusões (~45 s)
- "Na Parte Específica, escassez de água, bombas com mais de 20 anos e tecnologias motorizadas concentram as falhas, e o dashboard junta o Random Forest para triagem e a Árvore para auditoria. Na Parte Comum, vimos a importância do `StandardScaler` e os limites do K-Means com 7 notas desbalanceadas."

### Slide 32: Limitações (~45 s)
- "Limitações: ausência MAR em 6 regiões, recall de 27,0% em `functional needs repair`, amostras pequenas como `wind-powered` e, no Wine, as duplicatas mantidas e o efeito de `wine_type_red`."
- "Obrigado, professora."

---

## Checklist de entrega

- [ ] Gravar os 4 blocos (refazer só o bloco que der errado).
- [ ] Se chegarem os clipes do Arthur e do João Vitor, trocar o trecho dos slides 2 a 13 pelos deles.
- [ ] Juntar na ordem e conferir se o total fica entre 15 e 30 minutos.
- [ ] Subir no YouTube (pode ser "não listado") e enviar o link na atividade "Apresentação - Vídeo" até 03/12, 12h30.
