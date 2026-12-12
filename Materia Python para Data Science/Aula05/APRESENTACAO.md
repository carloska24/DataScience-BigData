# Preparação para a apresentação do projeto final

Material de estudo para apresentar o dashboard ao professor. Tem três partes:

1. o rascunho das 5 respostas, para revisar e passar para o README da entrega;
2. o roteiro da apresentação;
3. as perguntas que o professor pode fazer, com a resposta de cada uma.

Todos os números foram tirados do próprio app, com `random_state=42`. Antes de copiar as respostas para o README, leiam com o dashboard aberto e confiram cada número na tela. Se algum trecho não estiver com a cara de vocês, reescrevam do jeito que falariam.

---

## Parte 1. Rascunho das 5 respostas

### Números de apoio (tabela de médias do dashboard)

**K = 2**

| Grupo | Produção | Vibração | Corrente | Temperatura | Máquinas | Defeituosas |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Mais exigido | 720,29 | 3,94 | 16,34 | 62,68 | 55 | 20 (36,4%) |
| Mais leve | 584,18 | 2,17 | 10,00 | 47,87 | 45 | 5 (11,1%) |

**K = 3**

| Grupo | Produção | Vibração | Corrente | Temperatura | Máquinas | Defeituosas |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Alta produção | 796,23 | 2,74 | 15,33 | 59,06 | 39 | 0 (0%) |
| **Risco** | 530,25 | 5,67 | 16,43 | 67,28 | 24 | 24 (100%) |
| Carga leve | 597,97 | 1,93 | 9,63 | 45,50 | 37 | 1 (2,7%) |

**K = 4**

| Grupo | Produção | Vibração | Corrente | Temperatura | Máquinas | Defeituosas |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sobrecarga | 612,50 | 5,83 | 19,05 | 71,11 | 14 | 14 (100%) |
| Carga leve | 604,14 | 1,91 | 9,61 | 45,17 | 36 | 0 (0%) |
| Alta produção | 796,23 | 2,74 | 15,33 | 59,06 | 39 | 0 (0%) |
| Baixa produção e vibração alta | 411,55 | 5,19 | 12,52 | 61,52 | 11 | 11 (100%) |

Médias gerais (KPIs): temperatura 56,02 °C, corrente 13,48 A e vibração 3,14 mm/s.

> Os nomes dos grupos ("Risco", "Sobrecarga" etc.) foram dados por nós, olhando as médias. No dashboard eles aparecem só como 0, 1, 2 e 3, e o número de cada um muda quando o K muda.

### 1. Qual cluster apresenta a maior concentração de máquinas defeituosas?

Usando K = 3, o grupo com maior concentração de defeitos é o de vibração e temperatura altas. Ele tem 24 máquinas, e todas são defeituosas (100%). Das 25 máquinas defeituosas da base, 24 ficaram nesse grupo. Nos outros dois grupos, um não tem nenhuma defeituosa e o outro tem só 1 (a M10).

### 2. Quais características operacionais são predominantes nesse grupo?

Comparando com a média geral, esse grupo tem:

- **vibração alta:** 5,67 mm/s, contra 3,14 da média geral (quase o dobro);
- **temperatura alta:** 67,28 °C, contra 56,02 °C;
- **corrente acima da média:** 16,43 A, contra 13,48 A;
- **produção baixa:** 530 unidades, a menor entre os três grupos.

Ou seja, são máquinas que esquentam e vibram mais, consomem mais corrente e mesmo assim produzem menos. Faz sentido para equipamento com algum problema mecânico, porque ele trabalha mais "forçado" e rende menos.

### 3. Existem máquinas não defeituosas com comportamento semelhante ao das defeituosas? Justifique.

Sim. Com K = 3 o grupo de risco ficou só com defeituosas, mas olhando as máquinas uma a uma no gráfico de dispersão aparecem máquinas não defeituosas com valores na faixa das defeituosas:

- **M34, M41, M61, M85 e M93** têm vibração entre 4,0 e 4,7 mm/s. É bem acima da média geral (3,14), e a menor vibração entre as defeituosas é 2,61.
- **M03 e M06** têm temperatura de 67,55 °C e 68,60 °C, acima da média das próprias defeituosas (66,89 °C).
- Com K = 2, o grupo com mais defeitos tem 35 máquinas não defeituosas misturadas com 20 defeituosas. Isso mostra que essas máquinas também trabalham com corrente e temperatura mais altas.

O que diferencia essas máquinas das defeituosas é principalmente a **produção alta** (todas acima de 760 unidades). Por isso o K-Means as colocou no grupo de alta produção, e não no de risco. Mesmo assim, elas merecem atenção: podem ser máquinas que **ainda** não apresentaram defeito.

O caso contrário também acontece: a **M10** é defeituosa e caiu no grupo de carga leve. Ela tem vibração (2,61) e corrente (10,16) baixas, e o sinal do problema dela é outro, a produção muito baixa (376 unidades).

### 4. Alterar o número de clusters melhora a interpretação dos dados? Compare K = 2, K = 3 e K = 4.

Melhora até certo ponto.

- **K = 2:** os grupos ficam muito gerais. Um tem 36,4% de defeituosas e o outro 11,1%, então os defeitos ficam misturados com máquinas boas nos dois grupos. Dá para ver uma tendência, mas não para separar as máquinas com problema.
- **K = 3:** foi o resultado mais claro. Um grupo ficou só com defeituosas (24 de 24), e os outros dois separaram as máquinas boas em "alta produção" e "carga leve".
- **K = 4:** os grupos das máquinas boas continuam praticamente iguais, e o grupo de risco se divide em dois tipos de defeito:
  - **sobrecarga** (14 máquinas): corrente de 19,05 A e temperatura de 71,11 °C, as mais altas de todas;
  - **baixa produção com vibração alta** (11 máquinas): produz só 411 unidades, mas a corrente (12,52 A) está abaixo da média.

Conclusão: K = 3 é o melhor para separar defeituosas de não defeituosas. K = 4 acrescenta uma informação útil, que é mostrar que existem dois perfis diferentes de defeito. Testando K = 5 e 6, os grupos novos só dividem as máquinas boas e não acrescentam muito para a análise.

### 5. Como os agrupamentos obtidos podem auxiliar a empresa na elaboração de uma estratégia de manutenção preditiva?

- **Sinais de alerta:** os grupos mostram que vibração e temperatura altas, junto com produção baixa, são os principais sinais de defeito. A empresa pode monitorar essas variáveis e gerar um alerta quando uma máquina se aproximar do perfil do grupo de risco (por exemplo, vibração acima de 4 mm/s ou temperatura acima de 65 °C).
- **Prioridade de inspeção:** as máquinas não defeituosas com valores parecidos com os das defeituosas (M34, M41, M61, M85, M93, M03 e M06) deveriam ser inspecionadas primeiro, antes de quebrarem.
- **Ação certa para cada problema:** com K = 4 aparecem dois tipos de defeito, então a manutenção pode ser diferente para cada um. No grupo de sobrecarga (corrente e temperatura altas) a ideia é verificar a parte elétrica e o resfriamento. No grupo de baixa produção com vibração alta, a parte mecânica, como rolamentos, desalinhamento e desgaste.
- **Máquinas novas:** com o modelo treinado, as leituras de uma máquina nova podem ser classificadas em um dos grupos. Se ela cair no grupo de risco, a manutenção é chamada antes de o defeito acontecer.

---

## Parte 2. Roteiro da apresentação (5 a 7 minutos)

| Ordem | O que mostrar | O que falar |
| --- | --- | --- |
| 1 | Página inicial do app | O problema: a S&M Analytics quer entender o funcionamento das máquinas e apoiar a manutenção. |
| 2 | Barra lateral | Dá para carregar outro CSV pelo upload. Se nenhum arquivo for enviado, o app usa a base padrão. O slider escolhe o K de 2 a 6. |
| 3 | Tabela e KPIs | São 100 máquinas, 25 defeituosas (25%). Falar das médias de temperatura, corrente e vibração. |
| 4 | Gráficos exploratórios | Pizza: 75% boas e 25% defeituosas. Barras: a Tarde produz mais porque tem mais máquinas (40). Dispersão por status: as defeituosas (vermelho) ficam no canto de vibração e temperatura altas. |
| 5 | Explicar o K-Means | 4 variáveis, padronizadas com StandardScaler, status fora do treino. |
| 6 | Mudar o slider: 2, depois 3, depois 4 | Mostrar ao vivo a mudança nas barras por cluster e na tabela de médias. Em K = 3, um grupo com 100% de defeituosas. |
| 7 | Tabela de médias com K = 4 | Os dois perfis de defeito: sobrecarga, e baixa produção com vibração alta. |
| 8 | README no GitHub | Mostrar o repositório e as respostas às 5 perguntas. |

**Dica:** deixem o app já aberto e testado antes de começar. Se for apresentar em outro computador, rodem antes o `pip install -r requirements.txt`.

---

## Parte 3. Perguntas que o professor pode fazer

**O que é o K-Means?**
É um algoritmo de aprendizado não supervisionado que divide os dados em K grupos. Ele escolhe K centros, coloca cada máquina no centro mais próximo, recalcula os centros pela média das máquinas de cada grupo e repete até os grupos pararem de mudar.

**Por que é "não supervisionado"?**
Porque o modelo não recebe a resposta certa (o status). Ele encontra os grupos sozinho, só pela semelhança entre as máquinas.

**Por que o status não entrou no treino?**
Foi pedido no enunciado. Além disso, se o status entrasse, o modelo simplesmente separaria pelo status e não descobriria nada. Deixando de fora, dá para conferir depois se os grupos que ele encontrou batem com os defeitos, e no nosso caso bateram bem.

**Para que serve o StandardScaler?**
Ele deixa todas as variáveis na mesma escala (média 0 e desvio padrão 1). Sem isso, a produção, que fica na casa das centenas, pesaria muito mais na distância do que a vibração, que fica entre 0 e 7, e o K-Means praticamente só olharia a produção.

**Para que serve o `random_state=42`?**
O K-Means começa com centros escolhidos ao acaso. Fixando o `random_state`, o resultado é sempre o mesmo, e os números do README batem com o que aparece na tela.

**E o `n_init=10`?**
O algoritmo roda 10 vezes com pontos de partida diferentes e fica com o melhor resultado. Isso evita ficar preso num agrupamento ruim.

**Por que a dispersão por cluster parece um pouco misturada?**
Porque o modelo usou 4 variáveis e o gráfico mostra só 2 (vibração e temperatura). Duas máquinas podem estar perto no gráfico e longe na produção ou na corrente.

**Qual o melhor K?**
Para separar defeituosas de não defeituosas, K = 3. Para entender os tipos de defeito, K = 4. (Existe o método do cotovelo para escolher o K, mas o enunciado pedia a comparação entre 2, 3 e 4.)

**Por que o número do cluster muda quando muda o K?**
O número é só um rótulo que o algoritmo dá. Por isso os grupos foram comparados pelas médias, não pelo número.

**Para que serve o `@st.cache_data`?**
O Streamlit roda o script inteiro de novo a cada clique. O cache evita ler o CSV de novo toda vez.

**Como o gráfico de barras agrupadas conta as máquinas?**
Com o `px.histogram`, que conta quantas linhas existem em cada combinação, por exemplo turno e status. Com `barmode="group"` as barras ficam lado a lado.

**Como foram feitos os KPIs?**
- **Total de máquinas:** `len(df)`.
- **Defeituosas:** a quantidade de linhas com status `Defeituosa`.
- **Percentual:** defeituosas dividido pelo total, vezes 100.
- **Médias de temperatura, corrente e vibração:** o `.mean()` de cada coluna.
