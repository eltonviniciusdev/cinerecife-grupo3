PRECO_INTEIRA = 28.00          # valor da sua variante
CAPACIDADE = 45                # valor da sua variante
CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)   # 0 = Livre

Dia_Promocional = "quarta-feira"  
Desconto_Promocional = 0.5         

filmes = [
    {"codigo": 101, "titulo": "Maré Alta no Capibaribe", "genero": "Drama",
     "classificacao": 12, "duracao": 110, "sessoes": ("14:00", "19:00"),
     "ocupados": {"14:00": set(), "19:00": set()}},
    {"codigo": 102, "titulo": "Robôs do Sertão", "genero": "Ficção científica",
     "classificacao": 10, "duracao": 95, "sessoes": ("15:30", "18:00", "20:30"),
     "ocupados": {"15:30": set(), "18:00": set(), "20:30": set()}},
    {"codigo": 103, "titulo": "O Segredo do Casarão", "genero": "Terror",
     "classificacao": 16, "duracao": 102, "sessoes": ("21:00",),
     "ocupados": {"21:00": set()}},
    {"codigo": 104, "titulo": "Frevo no Pé", "genero": "Comédia",
     "classificacao": 0, "duracao": 88, "sessoes": ("13:00", "16:00"),
     "ocupados": {"13:00": set(), "16:00": set()}},
    {"codigo": 105, "titulo": "A Lenda do Cangaço", "genero": "Aventura",
     "classificacao": 14, "duracao": 120, "sessoes": ("17:00", "20:00"),
     "ocupados": {"17:00": set(), "20:00": set()}},
]

vendas = []   # cada venda será um dictionary
produtos = {
    "pipoca": {"nome": "Pipoca média", "preco": 18.00, "estoque": 30},
    "refri": {"nome": "Refrigerante 500 ml", "preco": 9.00, "estoque": 40},
    "agua": {"nome": "Água 500 ml", "preco": 5.00, "estoque": 25},
    "chocolate": {"nome": "Chocolate", "preco": 7.50, "estoque": 20},
}

vendas_bomboniere = []   # cada venda será um dictionary


# Responsável: Elton Vinicius De Santana Santos

def ler_inteiro(mensagem, minimo, maximo):
    while True:
        valor = input(mensagem).strip()
        if valor.isdigit():
            valor = int(valor)
            if minimo <= valor <= maximo:
                return valor
        print(f"Valor inválido. Digite um número entre {minimo} e {maximo}.")

def buscar_filme(filmes, codigo):
    for filme in filmes:
        if filme["codigo"] == codigo:
            return filme
    return None

def exibir_menu():
    print("\n===== CINERECIFE =====")
    print("1 - Listar filmes em cartaz")
    print("2 - Cadastrar filme")
    print("3 - Remover filme")
    print("4 - Buscar filmes por gênero")
    print("5 - Vender ingresso")
    print("6 - Cancelar venda")
    print("7 - Relatório da bilheteria")
    print("8 - Bomboniere (só grupos de 4 ou 5 integrantes)")
    print("0 - Sair")

print("=========================================")
print("       CINERECIFE · Grupo 3 · Variante 4-5")
print("=========================================")
print("Elton Vinicius De Santana Santos........ Matrícula  254878")
print("Arthur Severino Antonio Dos Santos ......... Matrícula 255131")
print("Vitor Dourado Oliveira de Santana ......... Matrícula  256571")
print("Guilherme Rodrigues Haver ....... Matrícula 259256")
print("=========================================")

def exibir_resumo(vendas):
    if not vendas:
        print("Nenhuma venda realizada.")
        return

    print("=====\nResumo das vendas =====")
    for venda in vendas:
        print(f"Filme: {venda['filme']}, Sessão: {venda['sessao']}, "
              f"Total arrecadado: R${venda['valor_total']:.2f}")
    print("Obrigado por usar o CineRecife! Até logo.")

def remover_filme(filmes, vendas):
    for listar in filmes:
        print(f"Filme: {listar['titulo']}, Código: {listar['codigo']}")

    codigo = ler_inteiro("\nDigite o código do filme a ser removido: ", 100, 999)
    filme = buscar_filme(filmes, codigo)

    if filme:
        vendas_filme = [venda for venda in vendas if venda['filme'] == filme['titulo']]
        if vendas_filme:
            print("Não é possível remover o filme. Existem vendas registradas para este filme.")
            return
        filmes.remove(filme)
        print(f"Filme '{filme['titulo']}' removido com sucesso.")
    else:
        print("Filme não encontrado.")

# Responsável: Vitor Dourado Oliveira de Santana

def validar_idade(idade, classificacao):
    return idade >= classificacao


def calcular_preco(tipo="inteira", promocional=False):
    preco = PRECO_INTEIRA
    if tipo == "meia":
        preco = preco / 2
    if promocional:
        preco = preco - preco * Desconto_Promocional
    return round(preco, 2)


def vender_ingresso(filmes, vendas, promocional):
    codigo = ler_inteiro("Código do filme: ", 0, 999)
    filme = buscar_filme(filmes, codigo)
    if filme is None:
        print("Filme não encontrado.")
        return

    sessoes = filme["sessoes"]
    for i in range(len(sessoes)):
        print(i + 1, "-", sessoes[i])

    escolha = ler_inteiro("Escolha a sessão: ", 1, len(sessoes))
    horario = sessoes[escolha - 1]
    ocupados = filme["ocupados"][horario]

    if len(ocupados) >= CAPACIDADE:
        print("Sessão lotada.")
        return

    idade = ler_inteiro("Idade do cliente: ", 0, 130)
    classificacao = filme["classificacao"]
    if not validar_idade(idade, classificacao):
        print(f"Venda bloqueada: filme para maiores de {classificacao} anos")
        return

    preferencial = input("Cliente preferencial? (S/N): ").strip().upper()
    while preferencial not in ("S", "N"):
        preferencial = input("Digite S ou N: ").strip().upper()

    primeiro = 1
    if preferencial == "N":
        primeiro = 6
        print("Os assentos de 1 a 5 são preferenciais.")

    livres = [n for n in range(primeiro, CAPACIDADE + 1) if n not in ocupados]
    if not livres:
        print("Só restam assentos preferenciais.")
        return

    print("Assentos disponíveis:", livres)
    assento = ler_inteiro("Escolha o assento: ", primeiro, CAPACIDADE)
    while assento not in livres:
        assento = ler_inteiro("Assento ocupado. Escolha outro: ", primeiro, CAPACIDADE)

    escolha = ler_inteiro("1 - Inteira ou 2 - Meia: ", 1, 2)
    if escolha == 1:
        tipo = "inteira"
    else:
        tipo = "meia"

    valor = calcular_preco(tipo, promocional)
    titulo = filme["titulo"]

    vendas.append({
        "filme": titulo,
        "codigo": codigo,
        "sessao": horario,
        "assento": assento,
        "tipo": tipo,
        "valor_total": valor
    })
    ocupados.add(assento)

    print("Comprovante")
    print("Filme:", titulo)
    print("Sessão:", horario)
    print("Assento:", assento)
    print("Ingresso:", tipo)
    print(f"Total: R$ {valor:.2f}")


# Responsável: Arthur Severino Antonio Dos Santos

def listar_filmes_em_cartaz(filmes):
    if not filmes:
        print(f"Não há Filmes Cadastrados")
        return
    for filme in filmes:
        print(f"Código: {filme['codigo']} | Titulo: {filme['titulo']} | Genero: {filme['genero']} | Classificação: {filme['classificacao']} | duração: {filme['duracao']} | Sessões: {filme['sessoes']} | Ocupados: {filme['ocupados']}")

def cadastrar_filme(filmes):
    codigo = ler_inteiro("Código: ", 100,999)
    encontrado = buscar_filme(filmes, codigo)
    if encontrado is not None:
        print("Esse codigo já está cadastrado!")
        return
    titulo = input("digite o titulo do filme: ").strip()
    while not titulo:
        titulo = input("digite o titulo do filme: ").strip()
    genero = input("digite o genero do filme: ").strip()
    while not genero:
        genero = input("digite o genero do filme: ").strip()
    classificacao = ler_inteiro("Classifição: ", 0,18)
    while classificacao not in CLASSIFICACOES_VALIDAS:
        print("Opção inválida! as idades aceitas são: ", CLASSIFICACOES_VALIDAS)
        classificacao = ler_inteiro("Classifição: ", 0,18)
    duracao = ler_inteiro("Duração: ", 30, 400)
    qtd = ler_inteiro("Quantas sessões deseja cadastrar? ", 1, 5)
    lista_sessoes = []

    for i in range(qtd):
         print(f"--- Horário {i + 1} ---")
         hora = ler_inteiro("Hora (0 a 23): ", 0, 23)
         minuto = ler_inteiro("Minuto (0 a 59): ", 0, 59)
         sessoes = f"{hora:02d}:{minuto:02d}"
         lista_sessoes.append(sessoes)
    sessoes_tupla = tuple(lista_sessoes)
    ocupados = {}
    for s in sessoes_tupla:
        ocupados[s] = set()
    novo_filme = {
        "codigo": codigo,
        "titulo": titulo,
        "genero": genero,
        "classificacao": classificacao,
        "duracao": duracao,
        "sessoes": sessoes_tupla,
        "ocupados": ocupados
    }
    filmes.append(novo_filme)
    print("Cadastro realizado com sucesso!")

def buscar_filmes_por_genero(filmes):
    if not filmes:
        print("Nenhum Filme Cadastrado.")
        return
    genero_buscado = input("digite o genero: ").strip()
    while not genero_buscado:
        genero_buscado = input("Opção inválida! Digite o genero: ").strip()
    encontrou = False
    for filme in filmes:
        if filme['genero'].lower() == genero_buscado.lower():
            print(f"Código: {filme['codigo']} | Titulo: {filme['titulo']}")
            encontrou = True
    if not encontrou:
        print("Nenhum filme encontrado para esse género.")

def cancelar_venda(filmes, vendas):
    if not vendas:
        print("Não há vendas para cancelar.")
        return
    for i, v in enumerate(vendas, start=1):
        print(f"{i} - filme: {v['filme']} | sessao: {v['sessao']} | assento: {v['assento']}")
    escolha = ler_inteiro("Digite o número de vendas para cancelar: ", 1, len(vendas))
    venda = vendas[escolha - 1]

    filme = buscar_filme(filmes, venda['codigo'])
    if filme is not None:
        sessao = venda['sessao']
        if sessao in filme['ocupados']:
            filme['ocupados'][sessao].discard(venda['assento'])
    vendas.pop(escolha - 1)
    print("Venda cancelada e assento liberado!")
    
# Responsável: Vitor Dourado Oliveira de Santana

def mostrar_produtos(produtos):
    for codigo in produtos:
        preco = produtos[codigo]["preco"]
        estoque = produtos[codigo]["estoque"]
        print(f"{codigo} - R$ {preco:.2f} - Estoque: {estoque}")


def calcular_total_bomboniere(produtos, carrinho):
    total = 0
    for codigo in carrinho:
        total += produtos[codigo]["preco"]

    itens = set(carrinho)
    if "pipoca" in itens and "refri" in itens:
        total = total * 0.90

    return round(total, 2)


def vender_bomboniere(produtos, vendas_bomboniere):
    carrinho = []
    mostrar_produtos(produtos)

    while True:
        codigo = input("Digite um produto ou 0 para finalizar: ").strip().lower()

        if codigo == "0":
            break

        if codigo not in produtos:
            print("Produto não encontrado.")
        elif carrinho.count(codigo) >= produtos[codigo]["estoque"]:
            print("Não há mais unidades disponíveis.")
        else:
            carrinho.append(codigo)
            print("Adicionado:", codigo)

    if not carrinho:
        print("Carrinho vazio.")
        return

    total = calcular_total_bomboniere(produtos, carrinho)
    print("Carrinho:", carrinho)
    print(f"Total: R$ {total:.2f}")

    confirmar = input("Confirmar compra? S/N: ").strip().upper()
    while confirmar not in ("S", "N"):
        confirmar = input("Digite S ou N: ").strip().upper()

    if confirmar == "N":
        print("Compra cancelada.")
        return

    for codigo in carrinho:
        produtos[codigo]["estoque"] -= 1

    vendas_bomboniere.append({"itens": carrinho, "valor_total": total})

    print("Comprovante da bomboniere")
    for codigo in carrinho:
        print(produtos[codigo]["nome"])
    print(f"Total pago: R$ {total:.2f}")

# Responsável: Guilherme Rodrigues Haver / feito por mim Elton Vinicius De Santana Santos

def relatorio_bilheteria(vendas):
    if not vendas:
        print("Nenhuma venda realizada.")
        return

    total_arrecadado = sum(venda['valor_total'] for venda in vendas)

    ingressos_por_filme = {}
    for venda in vendas:
        filme = venda['filme']
        if filme not in ingressos_por_filme:
            ingressos_por_filme[filme] = 0
        ingressos_por_filme[filme] += 1
    print("===== Relatório da Bilheteria =====")
    print(f"Total de vendas: {len(vendas)}")
    print(f"Total arrecadado: R$ {total_arrecadado:.2f}")
    print("Ingressos vendidos por filme:")
    for filme, quantidade in ingressos_por_filme.items():
        print(f"  {filme}: {quantidade}")


# Responsável: Guilherme Rodrigues Haver

def exibir_produtos(produtos):
    for codigo, p in produtos.items():
        print(f"{codigo} - {p['nome']} | R$ {p['preco']:.2f} | Estoque: {p['estoque']}")


def calcular_ocupacao(filme, horario):
    ocupados = filme["ocupados"][horario]
    return len(ocupados) / CAPACIDADE * 100

# Menu principal, ative as funções quando necessario, depois pode deixar ativado.


# Menu principal

while True:
    exibir_menu()
    opcao = ler_inteiro("Escolha uma opção: ", 0, 8)

    if opcao == 1:
        listar_filmes_em_cartaz(filmes)
        
    elif opcao == 2:
        cadastrar_filme(filmes)
        
    elif opcao == 3:
        remover_filme(filmes, vendas)

    elif opcao == 4:
        buscar_filmes_por_genero(filmes)
        
    elif opcao == 5:
        resp = input("Hoje é dia promocional? (S/N): ").strip().upper()
        promocional = (resp == "S")
        vender_ingresso(filmes, vendas, promocional)

    elif opcao == 6:
        cancelar_venda(filmes, vendas)
        
    elif opcao == 7:
        relatorio_bilheteria(vendas)

    elif opcao == 8:
        vender_bomboniere(produtos, vendas_bomboniere)

    elif opcao == 0:
        exibir_resumo(vendas)
        print("Saindo...")
        break
