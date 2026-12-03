# Diário de desenvolvimento — CineRecife

## 01/12 — 1h — Elton Vinicius

- O que fizemos: fiz toda a parte inicial do sistema, colocando o código base (constantes da variante, lista de filmes com o 5º filme, vendas e produtos da bomboniere), o cabeçalho e o menu principal com while. Criei as funções exibir_menu(), ler_inteiro(), buscar_filme(), remover_filme() e exibir_resumo().
- Erro ou dificuldade: o menu e a mensagem inicial  junto com a função "ler_inteiro()" não queriam aparecer quando eu rodava o programa.
- Como resolvi:  revisei tanto o menu quanto a função ler_inteiro() e consegui fazer aparecer corretamente.
- Próximo passo: os colegas preenchem as funções deles em cima da base, e juntamos tudo para o 2º envio.

## 02/12 — 2h — Vitor Dourado

- O que fizemos: Fiquei com a parte da venda de ingressos. Minha parte envolve conferir a idade do cliente, escolher o assento e calcular o valor da entrada.

- Erro ou dificuldade: Achei difícil acompanhar todas as etapas da venda.

- Como resolvi: Acompanhei uma venda por vez, da escolha do filme até o comprovante.

- Próximo passo: Testar a opção 5 com o grupo e conferir se o preço do ingresso está certo.

## 02/12 — 2h — Arthur Santos

- O que fizemos: Implementei e corrigi a função cadastrar_filme, incluindo verificação de código duplicado, validação de classificação indicativa, cadastro de múltiplas sessões em tupla e inicialização do dicionário ocupados com conjuntos (set()) vazios, desenvolvi a função buscar_filmes_por_genero com validação de campo vazio e filtro que ignora letras maiúsculas e minúsculas, construí a função cancelar_venda compatível com as chaves de vender_ingresso, exibindo as vendas numeradas, liberando o assento no set do filme com .discard() e removendo o registro da lista com .pop().
- Erro ou dificuldade: O cadastrar_filme e o cancelar_venda fizeram eu quebrar um pouco a cabeça pra fazer funcionar pois sempre tinha algum erro de sintaxe ou logica.
- Como resolvi: Revisei todas as funções envolvidas e analisei os arquivos das aulas anteriores e consegui fazer funcionar corretamente com suas devidas sintaxes.
- Próximo passo: O meu colega Guilherme preenchera suas funções gerar_relatorio() e vender_bomboniere() dele em cima da base, e juntamos tudo para o 2º envio.

## 03/12 - Guilherme Haver

- Usei a IA pra fazer parte da minha função, por não saber oq fazer e por deixar pra fazer em cima da hora

## 03/12 — 2h — Vitor Dourado

- O que fizemos: Fiquei com a parte da bomboniere. O cliente escolhe os lanches, vê o total e confirma a compra.

- Erro ou dificuldade: Minha dúvida foi como controlar o estoque quando o cliente escolhe o mesmo produto mais de uma vez.

- Como resolvi: Antes de adicionar outra unidade, o programa conta quantas já estão no carrinho. O estoque só diminui quando o cliente confirma a compra.

- Próximo passo: Testar a opção 8 com o grupo e conferir se uma pipoca e um refrigerante ficam por R$ 24,30 com o desconto.

## 03/12 — 2h — Arthur Santos

- O que fizemos: Fiz aplicar_combo(carrinho, total) (com set para aplicar 10% de desconto quando há pipoca e refri) e simular_reajuste(vendas) (com map e lambda para simular 10% de aumento sobre valor_total), integrando aplicar_combo dentro de calcular_total_bomboniere.
- Erro ou dificuldade: O problema que tive era que a regra do combo já estava escrita diretamente em calcular_total_bomboniere e, ao extrair para a nova função, ficaram linhas antigas usando a variável itens (que não existe mais), gerando aviso de erro e duplicação da lógica.
- Como resolvi: Eu atualizei o código com git pull para confirmar o formato da lista carrinho, removi as linhas antigas em calcular_total_bomboniere deixando apenas a chamada aplicar_combo(carrinho, total) e verifiquei o arquivo sem avisos antes de enviar ao GitHub.
- Próximo passo: o grupo conferir certinho e entregar para o 2º envio.

