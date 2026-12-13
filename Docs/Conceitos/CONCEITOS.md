# Conceitos de algoritmos e estruturas de dados

Este guia complementa [Fundamentos de Python](../Fundamentos/FUNDAMENTOS.md): aqui o foco é escolher e compreender a estrutura usada para representar os dados, e não apenas a sintaxe da linguagem.

## 1. Algoritmo e estrutura de dados

Um algoritmo é uma sequência finita de passos que transforma uma entrada em uma saída. A estrutura de dados define como as informações ficam organizadas na memória e quais operações são convenientes. A escolha depende do que o programa precisa fazer com frequência: acessar por posição, buscar por chave, evitar duplicatas, inserir ou remover elementos.

## 2. Coleções básicas

| Estrutura | Organização | Acesso/uso típico | Exemplo no repositório |
| --- | --- | --- | --- |
| Lista (`list`) | Sequência ordenada e mutável; aceita repetidos | Acesso por índice e percurso | [`listas.py`](../../src/LISTAS/listas.py) |
| Conjunto (`set`) | Elementos únicos; sem índices | Pertinência e operações de conjuntos | [`sets.py`](<../../src/DICIONÁRIOS E SETS/sets.py>) |
| Dicionário (`dict`) | Pares de chave e valor | Consulta de valor por chave | [`dicioanrios-listas.py`](<../../src/DICIONÁRIOS E SETS/dicioanrios-listas.py>) |

Um dicionário mutável não pode ser elemento de um conjunto nem chave de outro dicionário. Para armazenar vários registros compostos, use, por exemplo, uma lista de dicionários. Um conjunto não promete uma ordem de exibição; ordene explicitamente com `sorted()` quando a ordem for necessária.

### Uma pergunta simples para escolher

![Diagrama para escolher entre lista, conjunto e dicionário](img/escolha-colecao.svg)

- Escolha **lista** quando a sequência dos itens importa, quando há repetidos ou quando você quer consultar pelo número da posição.
- Escolha **conjunto** quando o importante é manter cada valor uma única vez ou comparar quais itens existem em dois grupos. Não conte com posições nem ordem de impressão.
- Escolha **dicionário** quando cada informação tem um nome que serve para encontrá-la, como `"cidade"` ou `"telefone"`.
- Use **lista de dicionários** quando precisa guardar vários registros com campos nomeados, como uma lista de times, cada um com nome e cidade.

É possível combinar estruturas. A decisão não precisa ser "uma coleção para tudo": uma lista pode guardar dicionários; um dicionário pode guardar uma lista. Pense primeiro nas perguntas que o programa vai fazer aos dados.

## 3. Lista sequencial e lista ligada

Uma lista Python armazena uma sequência que pode ser acessada diretamente por índice. Inserir ou remover no início/meio pode exigir deslocar outros elementos. Em uma lista ligada, cada nó aponta para o próximo; uma lista duplamente ligada também aponta para o anterior. Para encontrar uma posição ou valor, é necessário seguir as referências nó a nó.

| Operação | Lista Python | Lista simplesmente ligada deste projeto | Lista duplamente ligada deste projeto |
| --- | --- | --- | --- |
| Acesso por índice | O(1) | Não implementado diretamente; percurso O(n) | Não implementado diretamente; percurso O(n) |
| Busca por valor | O(n) | O(n) | O(n) |
| Inserção no final | `append()`: O(1) amortizado | O(n), percorre desde a cabeça | O(1), mantém referência à cauda |

Os custos descrevem o crescimento esperado do trabalho à medida que a quantidade de elementos aumenta, não um tempo em segundos. Veja [`listas-simples-ligadas.py`](<../../src/LISTAS LIGADAS/listas-simples-ligadas.py>) e [`listas-duplamente-ligadas.py`](<../../src/LISTAS LIGADAS/listas-duplamente-ligadas.py>).

Uma lista Python pode ser comparada a gavetas numeradas em sequência: sabendo o número da gaveta, você vai direto até ela. Numa lista ligada, cada bilhete informa onde está o próximo; para encontrar o quinto, você passa pelo primeiro, segundo, terceiro e quarto. A lista ligada é útil para estudar referências e conexões, mas não é automaticamente melhor que a lista Python: a melhor escolha depende das operações necessárias.

Ao alterar uma lista ligada, não basta apagar o objeto da memória. É preciso mudar a referência que levava até ele. Se um nó do meio é removido, o anterior deve apontar para o próximo; na lista dupla, o próximo também deve apontar para o anterior. Os casos de lista vazia e remoção da cabeça ou da cauda precisam de cuidado especial.

## 4. Pilha e fila

Uma **pilha** segue LIFO (*Last In, First Out*): o último item inserido é o primeiro removido. `push` insere no topo; `pop` remove e devolve o topo; `peek` consulta o topo sem removê-lo. O exemplo usa `collections.deque` como armazenamento. O diagrama mostra a ordem dessas operações:

![Pilha LIFO: inserir e remover elementos no topo](img/pilha-lifo.svg)

Uma **fila** segue FIFO (*First In, First Out*): o primeiro elemento inserido é o primeiro removido. No exemplo [`fila.py`](<../../src/PILHA E FILA/fila.py>), `enqueue()` coloca itens no final e `dequeue()` retira o item do começo. Como a implementação usa `collections.deque`, essas operações nas extremidades são eficientes. `peek()` consulta o próximo item sem removê-lo.

![Fila FIFO: enqueue no final e dequeue na frente](img/fila-fifo.svg)

Uma fila lembra uma fila de atendimento: pessoas entram no final e a próxima pessoa atendida sai do começo. Já a pilha lembra uma pilha de pratos: o último colocado fica por cima e é o primeiro que pode ser retirado. O nome dessas regras indica a ordem em que os elementos saem; não descreve uma fila ou uma pilha física.

No código da pilha, `deque` é o recipiente usado por baixo. A classe `Pilha` oferece nomes que explicam as ações (`push`, `pop`, `peek`) e impede a remoção/leitura de uma pilha vazia com um erro explícito.

No código da fila, `deque` também é o recipiente usado por baixo, mas as operações acontecem em extremidades opostas: `enqueue()` acrescenta no final e `dequeue()` remove do começo. Tentar remover de uma fila vazia gera `IndexError`; consultar uma fila vazia com `peek()` retorna `None`.

![Pilha LIFO: inserir e remover elementos no topo](img/pilha-lifo.svg)

## 5. Recursão e pilha de execução

Uma função recursiva resolve partes menores do mesmo problema. O caso-base interrompe a recursão; o caso recursivo deve reduzir ou simplificar a entrada. Cada chamada pendente ocupa espaço na pilha de chamadas do Python. Portanto, recursão sem progresso até o caso-base pode exceder o limite de chamadas.

- [`recursao.py`](<../../src/RECURSÃO/recursao.py>) faz contagem regressiva até o caso-base.
- [`caso-base.py`](<../../src/RECURSÃO/caso-base.py>) abre bonecas de forma recursiva.
- [`caso-recursivo.py`](<../../src/RECURSÃO/caso-recursivo.py>) percorre uma árvore de departamentos e calcula valores.
- [`pilha-de-chamads.py`](<../../src/RECURSÃO/pilha-de-chamads.py>) encadeia funções para ilustrar chamadas aninhadas.
- [`pilha-recursiva.py`](<../../src/RECURSÃO/pilha-recursiva.py>) consulta categorias e subcategorias; apesar do nome, não é uma função recursiva.

![Passos de uma contagem regressiva recursiva](img/recursao-passo-a-passo.svg)

Na figura, cada número representa uma chamada que ainda não terminou. Quando a chamada chega ao zero, ela para de criar novas chamadas. Depois a execução retorna pelas chamadas que estavam aguardando. Essa pilha de execução é controlada pelo Python; não é a mesma estrutura que o programa cria com a classe `Pilha`.

No exemplo da árvore de departamentos, cada departamento pode conter outros departamentos. A função calcula o total do departamento atual e chama a si mesma para cada subdivisão. É um uso natural da recursão: a mesma regra funciona para o todo e para cada parte menor.

## 6. Notação O

A notação O descreve como o custo de um algoritmo cresce em função da entrada `n`, abstraindo detalhes de máquina:

- **O(1):** custo constante, como acessar um índice válido de uma lista.
- **O(log n):** crescimento logarítmico; a cada etapa, reduz-se substancialmente o espaço de busca.
- **O(n):** crescimento linear, como percorrer uma lista para procurar um valor.
- **O(n²):** crescimento quadrático, comum quando cada item é comparado com todos os demais por dois laços aninhados.
- **O(n³):** crescimento cúbico, como repetir uma operação para cada combinação de três índices em três laços aninhados.

Esses exemplos são referências gerais, não uma promessa de desempenho absoluto. Para estruturas e operações concretas deste repositório, consulte a tabela de custos em [Fundamentos](../Fundamentos/FUNDAMENTOS.md).

### Como entender a notação sem medir segundos

Imagine comparar o trabalho com uma lista pequena e outra cem vezes maior:

- **O(1), constante:** a operação faz aproximadamente o mesmo número de passos, como pegar diretamente um item pela posição conhecida.
- **O(n), linear:** pode ser necessário olhar cada item. Mais itens costumam significar proporcionalmente mais verificações.
- **O(n²), quadrático:** para cada item, outro percurso pode olhar muitos itens. Se dobrar a quantidade, o trabalho pode crescer perto de quatro vezes.
- **O(n³), cúbico:** três repetições que percorrem os `n` itens podem fazer o trabalho crescer perto de oito vezes quando a entrada dobra.
- **O(log n), logarítmico:** cada passo reduz a busca, por exemplo pela metade. É o que pode acontecer ao procurar em uma lista ordenada usando busca binária; esse algoritmo não está implementado nos exemplos atuais.

Em `O(n)`, a letra `n` representa a quantidade de dados. A notação ignora detalhes como modelo do computador, linguagem e pequenas diferenças entre comandos. Serve para comparar como soluções tendem a crescer quando recebem mais dados.

Dois laços aninhados nem sempre significam O(n²): é preciso olhar quantas vezes cada laço repete e qual tamanho de entrada cada um percorre. Mas quando ambos percorrem todos os `n` itens, o total pode se aproximar de `n × n`.

O exemplo [`o-n-cubico.py`](<../../src/BIG O NOTATION/o-n-cubico.py>) usa três laços que percorrem `n` valores cada; por isso, imprime `n × n × n` combinações e ilustra `O(n³)`.

### Aulas ao vivo e comparação entre custos

Os arquivos na pasta [`src/AULAS AO VIVO`](../../src/AULAS%20AO%20VIVO) e [`src/BIG O NOTATION`](../../src/BIG%20O%20NOTATION) servem para ligar a teoria ao comportamento real de código pequeno:

- [`aula-ao-vivo-1.py`](<../../src/AULAS AO VIVO/aula-ao-vivo-1.py>) percorre uma lista para descobrir o maior valor; o custo cresce linearmente com o número de itens.
- [`aula-ao-vivo-2.py`](<../../src/AULAS AO VIVO/aula-ao-vivo-2.py>) gera combinações em um duplo laço; o número de pares cresce em proporção ao quadrado da quantidade de times.
- [`aula-ao-vivo-3.py`](<../../src/AULAS AO VIVO/aula-ao-vivo-3.py>) constrói uma lista simplesmente ligada e percorre seus nós para contar os elementos; o custo total cresce linearmente com a quantidade de itens.
- [`o-n.py`](<../../src/BIG O NOTATION/o-n.py>) exemplifica busca linear em tempo `O(n)`.
- [`o-logn.py`](<../../src/BIG O NOTATION/o-logn.py>) representa a busca binária em tempo `O(log n)`.
- [`o-n-quadrado.py`](<../../src/BIG O NOTATION/o-n-quadrado.py>) mostra ordenação por comparação em `O(n²)`.
- [`o-nlogn.py`](<../../src/BIG O NOTATION/o-nlogn.py>) mostra a estratégia de divisão e conquista em `O(n log n)`.
- [`o-n-cubico.py`](<../../src/BIG O NOTATION/o-n-cubico.py>) mostra três laços aninhados com `n` repetições cada, totalizando `O(n³)`.

A ideia central não é memorizar a fórmula, mas perceber que um algoritmo pode "olhar" menos dados ou mais dados conforme a maneira em que ele organiza a tarefa.

## 7. Tabelas hash, dicionários e colisões

Uma tabela hash relaciona uma **chave** a um **valor**. Uma função hash transforma a chave em um valor usado para localizar onde guardar ou procurar o par. Em Python, `dict` e `set` usam tabelas hash por baixo; o programa consulta a coleção pela chave, sem calcular ou escolher manualmente uma posição.

No exemplo [`tabela-hash.py`](<../../src/TABELAS HASH/tabela-hash.py>), um catálogo usa o SKU como chave para encontrar os dados do produto. A consulta com `dict.get()` tem custo médio `O(1)`, mas isso não significa tempo zero nem garante esse custo em todos os casos.

![Fluxo conceitual de uma chave até o valor em uma tabela hash](img/tabela-hash.svg)

Uma **colisão** acontece quando chaves diferentes chegam à mesma posição. A tabela precisa lidar com isso e ainda distinguir as chaves: em Python, chaves com o mesmo hash são comparadas com igualdade (`__eq__`). O arquivo [`colisoes.py`](<../../src/TABELAS HASH/colisoes.py>) força hashes iguais para mostrar essa situação. Na prática, a implementação de `dict` gerencia colisões; a figura ilustra o conceito, não os detalhes internos do Python.

![Duas chaves diferentes que colidem na mesma posição](img/colisoes-hash.svg)

O **fator de carga** é a razão entre a quantidade de itens e a capacidade da tabela (`α = n / m`). Um valor maior indica uma tabela mais ocupada e pode aumentar a chance de colisões. A forma de tratar colisões e redimensionar a tabela afeta a interpretação desse valor; Python gerencia sua capacidade internamente, então ela não é consultada pelo exemplo.

![Exemplo de fator de carga com três itens em oito posições](img/fator-carga-hash.svg)

O arquivo [`fator-de-carga.py`](<../../src/TABELAS HASH/fator-de-carga.py>) calcula essa razão com valores didáticos. Já [`funcoes-hash.py`](<../../src/TABELAS HASH/funcoes-hash.py>) calcula um digest SHA-256 de um JSON ordenado. Esse digest criptográfico é diferente do hash interno usado para localizar chaves em um dicionário e, sozinho, não é uma assinatura digital.

## 8. JSON: carregar e salvar um arquivo

O exercício [`json-exemplo.py`](<../../src/DICIONÁRIOS E SETS/json-exemplo.py>) lê o arquivo `brasileirao.json` que está na mesma pasta do script. O desenho resume o caminho:

![Fluxo de leitura e gravação do exemplo JSON](img/leitura-json.svg)

1. `Path(__file__).with_name(...)` encontra o arquivo ao lado do script, mesmo que o comando tenha sido iniciado em outra pasta.
2. `with ... open("r")` abre para leitura e fecha o arquivo ao terminar o bloco.
3. `json.load()` converte o texto JSON em listas e dicionários Python.
4. O programa percorre os registros, procura os dados e atualiza a lista de títulos do Palmeiras.
5. `with ... open("w")` abre para gravação; `json.dump()` transforma os dados de volta em JSON.

O passo 5 substitui o conteúdo existente. O exercício verifica se o título que acrescenta já está na lista para não duplicá-lo em execuções repetidas, mas ainda grava o arquivo. Faça uma cópia do JSON antes de experimentar mudanças que queira preservar.

O script se chama `json-exemplo.py`, e não `json.py`, para que o nome local não esconda o módulo padrão `json` quando Python tentar importá-lo.

## 9. Árvores binárias

Uma árvore binária representa elementos a partir de uma estrutura hierárquica. O primeiro nó é a raiz; cada nó pode apontar para um filho à esquerda e um filho à direita. Um nó que não tem filhos é chamado de folha. O caminho entre a raiz e um nó é uma sequência de referências.

No exemplo [`arvore-binaria.py`](<../../src/ARVORE BINARIA/arvore-binaria.py>), o nó `50` é a raiz, `30` é o filho da esquerda e `70` é o filho da direita. Os nós não ficam automaticamente ordenados: o script demonstra apenas a relação pai-filho.

Uma árvore binária de busca adiciona uma regra de organização:

- valores menores que o nó atual ficam no lado esquerdo;
- valores maiores ficam no lado direito;
- valores iguais não são inseridos novamente pelo exemplo atual.

Esse desenho permite ignorar um lado inteiro durante uma busca. Ainda assim, a busca pode precisar percorrer todos os níveis em uma árvore muito desbalanceada.

![Estrutura de uma árvore binária de busca e seus percursos](img/arvore-binaria.svg)

### Inserção e busca

O exemplo [`arvore-binaria-busca.py`](<../../src/ARVORE BINARIA/arvore-binaria-busca.py>) usa esta sequência:

```text
50, 30, 70, 20, 40, 60, 80
```

O resultado será uma árvore cuja raiz é `50`; o lado esquerdo contém `30, 20, 40` e o lado direito contém `70, 60, 80`. Para inserir um valor, o algoritmo começa na raiz e compara o novo valor com o nó atual até encontrar uma posição vazia.

Na busca de `40`, o percurso é `50 -> 30 -> 40`: a comparação em `50` escolhe a esquerda e a comparação em `30` escolhe a direita. Na busca de `99`, o percurso chega a `80 -> None`; nesse ponto, o método informa que o valor não existe.

| Operação em árvore binária de busca | Árvore equilibrada | Árvore desbalanceada |
| --- | --- | --- |
| Inserir | O(log n) em média | Pode chegar a O(n) |
| Buscar | O(log n) em média | Pode chegar a O(n) |
| Percorrer todos os nós | O(n) | O(n) |
| Memória adicional da recursão | O(h), em que `h` é a altura | Pior caso O(n) |

Os custos dependem da altura `h`. Uma árvore equilibrada mantém `h` próximo de `log n`; uma árvore em forma de espeto pode ter `h = n`.

### Percursos

Percorrer significa visitar todos os nós sem esquecer nenhum. As formas recursivas usam a pilha de chamadas:

- **Em ordem:** visita o lado esquerdo, o nó atual e o lado direito. Em uma árvore binária de busca, a saída fica em ordem crescente.
- **Pré-ordem:** visita o nó atual antes dos filhos.
- **Pós-ordem:** visita os filhos antes do nó atual.

No exemplo atual, `exibir_em_ordem()` cria uma lista vazia, percorre os lados esquerdo e direito com recursão e acrescenta cada valor à lista.

### Árvore AVL

A classe [`ArvoreAVL`](<../../src/ARVORE BINARIA/arvores-balanceadas.py>) mantém o princípio da árvore binária de busca e acrescenta balanceamento. Cada nó guarda uma altura. O fator de balanceamento compara a altura da subárvore esquerda com a da subárvore direita.

Se o fator estiver fora do intervalo permitido, uma ou duas rotações reorganizam os nós. Isso mantém a diferença de altura dos filhos controlada:

```text
10, 20, 30  -> desbalanceamento Direita-Direita -> rotação à esquerda
30, 20, 10  -> desbalanceamento Esquerda-Esquerda -> rotação à direita
20, 10, 30  -> desbalanceamento Esquerda-Direita -> esquerda e direita
10, 30, 20  -> desbalanceamento Direita-Esquerda -> direita e esquerda
```

A demonstração insere `10, 20, 30, 40, 50` e mostra a estrutura final. Outra demonstração insere `1` até `1023` em ordem crescente e compara uma árvore comum, que seria um espeto, com a AVL, cuja altura cresce logaritmicamente.

### Inverter uma árvore

[`inerter-arvore-binaria.py`](<../../src/ARVORE BINARIA/inerter-arvore-binaria.py>) recebe a raiz de uma árvore e troca os filhos de cada nó:

```python
no.esquerda, no.direita = no.direita, no.esquerda
```

Depois a função chama a si mesma para inverter as subárvores esquerda e direita. A operação é um espelhamento: os valores continuam os mesmos, mas a direção esquerda-direita muda em cada nível.

## 10. Como navegar pelos exemplos

| Se quer entender... | Comece por... | Depois experimente... |
| --- | --- | --- |
| Posições numa sequência | `src/LISTAS/listas.py` | `tamanho-listas.py`, `adicionar-elementos.py` e `remover.py` |
| Repetir instruções | `src/LISTAS/loop-for.py` | `operacoes-com-listas.py` e `matrizes.py` |
| Escolher entre grupos e fichas | `src/DICIONÁRIOS E SETS/sets.py` | `dicioanrios-listas.py` e `json-exemplo.py` |
| Consultar valores por chave e estudar colisões | `src/TABELAS HASH/tabela-hash.py` | `funcoes-hash.py`, `colisoes.py` e `fator-de-carga.py` |
| Guardar itens por ordem de saída | `src/PILHA E FILA/pilhas.py` | Observe o caso de pilha vazia e o método `peek()` |
| Conectar elementos | `src/LISTAS LIGADAS/listas-simples-ligadas.py` | Compare com `listas-duplamente-ligadas.py` |
| Resolver um problema em chamadas menores | `src/RECURSÃO/recursao.py` | Compare o caso-base com a árvore em `caso-recursivo.py` |
| Representar valores em uma hierarquia | `src/ARVORE BINARIA/arvore-binaria.py` | Compare com a busca em `arvore-binaria-busca.py` |
| Controlar altura de uma árvore binária | `src/ARVORE BINARIA/arvores-balanceadas.py` | Observe as rotações e compare com `inerter-arvore-binaria.py` |
| Comparar custo de algoritmos | `src/BIG O NOTATION/o-n.py` | Explore também `o-logn.py`, `o-n-quadrado.py`, `o-nlogn.py` e `o-n-cubico.py` |
| Reforçar conceitos com exercícios de aula | `src/AULAS AO VIVO/aula-ao-vivo-1.py` | Veja também `aula-ao-vivo-2.py` para o chaveamento e `aula-ao-vivo-3.py` para a lista ligada |

## 11. Palavras que aparecem nos exemplos

| Palavra | Significado em linguagem simples |
| --- | --- |
| **Algoritmo** | Uma receita de passos para transformar uma entrada em um resultado. |
| **Coleção** | Um lugar para guardar vários valores, como uma lista ou um dicionário. |
| **Índice** | O número que indica a posição de um item numa lista; começa em zero. |
| **Chave** | O nome usado para encontrar um valor dentro de um dicionário. |
| **Mutável** | Algo que pode ser alterado depois de criado. Uma lista é mutável. |
| **Método** | Uma ação ligada a um objeto; por exemplo, `frutas.append("uva")` acrescenta um item à lista. |
| **Nó** | Uma peça de uma lista ligada: guarda um dado e uma ou mais ligações para outras peças. |
| **Referência** | Uma ligação que permite encontrar outro objeto, como a ligação de um nó ao próximo. |
| **Caso-base** | A regra que faz uma função recursiva parar de chamar a si mesma. |
| **Pilha de chamadas** | A lista interna de tarefas que Python ainda precisa terminar quando funções chamam outras funções. |
| **JSON** | Um formato de texto para guardar informações de forma organizada e trocar esses dados entre programas. |
| **Hash** | Um valor calculado a partir de uma chave para apoiar sua localização em uma tabela hash. |
| **Colisão** | Quando chaves diferentes produzem o mesmo hash ou apontam para a mesma posição da tabela. |
| **Fator de carga** | A razão entre a quantidade de itens armazenados e a capacidade da tabela hash. |
| **Raiz** | O nó inicial de uma árvore. |
| **Filho** | O nó ligado abaixo de outro nó pela referência esquerda ou direita. |
| **Folha** | Um nó que não possui filho esquerdo nem direito. |
| **Árvore binária de busca** | Uma árvore que coloca valores menores à esquerda e maiores à direita. |
| **Percurso em ordem** | Visita recursivamente esquerda, nó atual e direita. Em uma árvore de busca, produz uma ordem crescente. |
| **Árvore AVL** | Árvore binária de busca balanceada que usa alturas e rotações para controlar o crescimento. |
| **O(n)** | Uma forma curta de dizer que o trabalho pode crescer junto com a quantidade de itens `n`. |

Quando surgir outra palavra nova, use os exemplos como contexto: observe que dado entra, qual ação é feita e qual resultado sai. O objetivo não é decorar nomes, mas conseguir explicar o que o programa faz.
