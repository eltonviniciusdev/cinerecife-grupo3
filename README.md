# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo 3

| Integrante                         | Matrícula | Usuário GitHub  | Funções sob sua responsabilidade                                                                                         |
| ---------------------------------- | ---------- | ---------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Elton Vinicius De Santana Santos   | 254878     | eltonviniciusdev | exibir_menu(), ler_inteiro(), buscar_filme(), remover_filme(), exibir_resumo(), relatorio_bilheteria()                     |
| Arthur Severino Antonio Dos Santos | 255131     | ArthurSantos-BR  | listar_filmes_em_cartaz(), cadastrar_filme(), buscar_filmes_por_genero(), cancelar_venda()                                 |
| Vitor Dourado Oliveira de Santana  | 256571     | vitordourado524  | validar_idade(), calcular_preco(), vender_ingresso(), mostrar_produtos(), calcular_total_bomboniere(), vender_bomboniere() |
| Guilherme Rodrigues Haver          | 259256     | Haver489         | exibir_produtos(), calcular_ocupacao()                                                                                     |

- Líder: Elton Vinicius De Santana Santos
- Variante (pela matrícula do(a) líder): 8-9 — R$ 26,00, sexta-feira, 35%, 36 assentos, Ficção científica

> Observação: o Guilherme teve dificuldade com Python, então o grupo redividiu as partes. Ele ficou com as funções exibir_produtos() e calcular_ocupacao(), e o relatório passou para o Elton.

## Como executar

1. Tenha o Python 3 instalado (ou use o Codespaces / Colab).
2. Baixe o arquivo `cinerecife.py`.
3. No terminal, rode: `python cinerecife.py`

## Funcionalidades

- [ ] Listar filmes
- [ ] Cadastrar filme
- [ ] Remover filme
- [ ] Buscar por gênero
- [ ] Vender ingresso
- [ ] Cancelar venda
- [ ] Relatório
- [ ] Bomboniere

## Estruturas de dados utilizadas

* **Listas (list):** armazenamento de filmes, vendas, produtos no carrinho e outros registros.
* **Dicionários (dict):** organização de informações dos filmes, vendas e produtos.
* **Tuplas (tuple):** armazenamento dos horários das sessões.
* **Conjuntos (set):** controle dos assentos ocupados, evitando duplicidade de reservas.

## Como funciona cada parte

## 📚 Estruturas de Dados Utilizadas

O sistema CineRecife utiliza quatro estruturas de dados principais da linguagem Python: Listas, Dicionários, Tuplas e Conjuntos. Cada uma possui uma função específica dentro do funcionamento do sistema.

### 1. Listas (list)

As listas permitem armazenar vários elementos dentro de uma única variável. Elas são utilizadas quando precisamos guardar diferentes informações e podemos adicionar ou remover elementos durante a execução do programa.

**Como funciona no sistema:**

No CineRecife, as listas são utilizadas para armazenar os filmes cadastrados, as vendas realizadas e os produtos adicionados ao carrinho da bomboniere.

**Exemplo no código:**

```python
filmes = [
    {"codigo": 101, "titulo": "Maré Alta no Capibaribe"},
    {"codigo": 102, "titulo": "Robôs do Sertão"}
]
```

Nesse exemplo, a variável `filmes` armazena vários filmes. Cada novo filme pode ser adicionado à lista utilizando o método `append()`.

### 2. Dicionários (dict)

Os dicionários armazenam informações por meio de pares de chave e valor. Cada chave identifica uma informação específica, facilitando o acesso e a organização dos dados.

**Como funciona no sistema:**

No CineRecife, são utilizados para armazenar os dados dos filmes, como código, título, gênero, classificação indicativa, duração e sessões. Também são utilizados para organizar as vendas e os produtos da bomboniere.

**Exemplo no código:**

```python
filme = {
    "codigo": 101,
    "titulo": "Maré Alta no Capibaribe",
    "genero": "Drama",
    "classificacao": 12
}
```

Nesse exemplo, cada chave representa uma informação do filme. Para acessar o título, por exemplo, utilizamos `filme["titulo"]`.

### 3. Tuplas (tuple)

As tuplas armazenam vários elementos em uma sequência ordenada. Diferentemente das listas, seus elementos não podem ser alterados diretamente após a criação.

**Como funciona no sistema:**

No CineRecife, são utilizadas para armazenar os horários das sessões de cada filme, mantendo os horários cadastrados em uma sequência fixa.

**Exemplo no código:**

```python
sessoes = ("14:00", "19:00")
```

Nesse exemplo, o filme possui duas sessões cadastradas. O sistema pode consultar esses horários para apresentar as opções disponíveis ao cliente.

### 4. Conjuntos (set)

Os conjuntos armazenam elementos sem permitir duplicidades. Isso significa que um mesmo elemento não pode aparecer mais de uma vez dentro do conjunto.

**Como funciona no sistema:**

No CineRecife, são utilizados para controlar os assentos ocupados em cada sessão, evitando que um mesmo assento seja vendido mais de uma vez.

**Exemplo no código:**

```python
ocupados = {1, 2, 5, 8}
```

Nesse exemplo, os assentos 1, 2, 5 e 8 já estão ocupados.

O método `add()` adiciona um novo assento ao conjunto, enquanto `discard()` remove um assento quando uma venda é cancelada.

```python
ocupados.add
```

Grupo 3

| Integrante                         | Matrícula | Usuário GitHub  | Funções sob sua responsabilidade                                                                                         |
| ---------------------------------- | ---------- | ---------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Elton Vinicius De Santana Santos   | 254878     | eltonviniciusdev | exibir_menu(), ler_inteiro(), buscar_filme(), remover_filme(), exibir_resumo(), relatorio_bilheteria()                     |
| Arthur Severino Antonio Dos Santos | 255131     | ArthurSantos-BR  | listar_filmes_em_cartaz(), cadastrar_filme(), buscar_filmes_por_genero(), cancelar_venda()                                 |
| Vitor Dourado Oliveira de Santana  | 256571     | vitordourado524  | validar_idade(), calcular_preco(), vender_ingresso(), mostrar_produtos(), calcular_total_bomboniere(), vender_bomboniere() |
| Guilherme Rodrigues Haver          | 259256     | Haver489         | exibir_produtos(), calcular_ocupacao()                                                                                     |

- Líder: Elton Vinicius De Santana Santos
- Variante (pela matrícula do(a) líder): 8-9 — R$ 26,00, sexta-feira, 35%, 36 assentos, Ficção científica

```
(COLEM AQUI a saída real do terminal de uma venda completa: rodem o programa, façam uma venda e copiem o que apareceu.)
```

## Maior dificuldade e como resolvi

(ESCREVAM UM PARÁGRAFO.)

## Declaração de Uso de Inteligência Artificial

Marque UMA opção:

- [ ] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [X] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

| Integrante | Ferramenta | Data          | Pergunta feita (copie exatamente)                                                     | O que fez com a resposta                                                                                                                                                               |
| ---------- | ---------- | ------------- | ------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Elton      | Claude     | 30/11         | Enviei o link do enunciado e pedi: "preciso que você explique como é esse trabalho" | Usei a explicação para entender o projeto. Obs.: enviar o enunciado está na lista do que não pode; declaro para ser transparente.                                                  |
| Elton      | Claude     | 30/11         | "agora preciso que você divida o trabalho, para cada um ficar com sua parte"         | Usei como base para dividir as funções entre os integrantes.                                                                                                                         |
| Elton      | Claude     | 01/12         | "não entendi o 5 passo" / "não entendi o 7" / "e pra criar uma função?"           | Explicação de conceitos (cabeçalho, pergunta do dia, list comprehension com sum()). Escrevi o código sozinho.                                                                      |
| Elton      | Claude     | 01/12 e 03/12 | Colei meu código e pedi para verificar erros e se estava coerente                    | A IA recusou revisar o código. Usei só a lista de conferência genérica baseada no enunciado. Obs.: colar o código está na lista do que não pode; declaro para ser transparente. |
| Elton      | Claude     | 01/12         | Pedi para organizar meu registro do DIARIO.md no modelo                               | Organizou o texto e corrigiu a ortografia, mantendo o que eu escrevi.                                                                                                                  |
| Elton      | Claude     | 03/12         | Pedi ajuda para preencher o README no modelo                                          | Preencheu só os dados (nomes, matrículas, usuários, funções e variante). As explicações foram escritas por cada integrante.                                                     |
|            |            |               |                                                                                       |                                                                                                                                                                                        |

Declaramos que todo o código deste repositório foi escrito pelos integrantes do grupo.
