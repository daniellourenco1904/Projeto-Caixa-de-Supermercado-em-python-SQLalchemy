import csv
from tabulate import tabulate

def ler_produtos_csv(nome_arquivo):
    produtos = []
    try:
        with open(nome_arquivo, newline='', encoding='utf-8') as arquivo:
            leitor = csv.reader(arquivo)
            for linha in leitor:
                if linha:
                    id = int(linha[0])
                    nome = linha[1]
                    estoque = int(linha[2])
                    preco = float(linha[3])
                    produtos.append([id,nome,estoque,preco])
    except FileNotFoundError:
        print(f"Erro: o arquivo '{nome_arquivo}' não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro ao ler o arquivo: {e}")

    return produtos

def gravar_produtos_csv(nome_arquivo, produtos):
    try:
        with open(nome_arquivo, 'w', newline='', encoding='utf-8') as arquivo:
            escritor=csv.writer(arquivo)
            for produto in produtos:
                escritor.writerow(produto)
        print(f"Arquivo '{nome_arquivo}' atualizado com sucesso!")
    except Exception as e:
        print(f"Ocorreu um erro ao gravar o arquivo: {e}")

def adicionar_produto_carrinho(produtos, produtos_carrinho):
    try:
        id_produto = int(input("Digite o id do produto a ser adicionado: "))
        qtd_produto = int(input("Digite a quantidade de unidades do produto: "))
    except ValueError:
        print("Erro: digite números válidos.")
        return
    if qtd_produto<=0:
        print("quantidade de produtos não pode ser menor que 1.")
        return
    for p in produtos:
        if p[0] == id_produto:
            if qtd_produto>p[2]:
                print("Estoque insuficiente.")
                return
            preco_total_item = p[3] * qtd_produto
            produtos_carrinho.append([p[0], p[1], qtd_produto, p[3], preco_total_item])
            print("Produto adicionado.")
            return
    print("Erro: produto não cadastrado. ")
    return
        
def atualizar_estoque(produtos, produtos_carrinho):
    for p1 in produtos_carrinho:
        for p2 in produtos:
            if p1[0] == p2[0]:
                p2[2] -= p1[2]

def gerar_nota_fiscal(produtos_carrinho):
    tabela = []
    total_geral = 0
    total_itens = 0

    for item_carrinho in produtos_carrinho:
        qtd = item_carrinho[2]
        nome = item_carrinho[1]
        preco = item_carrinho[3]
        total_item = item_carrinho[4]
        tabela.append([nome, qtd, f"R$ {preco:.2f}", f"R$ {total_item:.2f}"])
        total_geral += total_item
        total_itens += qtd

    pedidos_clientes.append(total_geral)

    print("=== NOTA FISCAL ===")
    print(tabulate(tabela, headers=["Produto", "Quantidade", "Preço", "Total"], tablefmt="grid"))
    print(f"Número total de itens: {total_itens}")
    print(f"Valor total da compra: R$ {total_geral:.2f}\n")

def menu_cliente(produtos,produtos_carrinho):
    produtos_carrinho.clear()
    while True:
        try:
            print("1 - Adicionar produto")
            print("2 - Finalizar atendimento")
            escolha = int(input("Escolha uma opção: "))
            if escolha == 1:
                adicionar_produto_carrinho(produtos,produtos_carrinho)
            elif escolha == 2:
                atualizar_estoque(produtos,produtos_carrinho)
                gerar_nota_fiscal(produtos_carrinho)
                print("Finalizando atendimento.")
                return
        except Exception as e:
            print(f"Ocorreu um erro: {e}")
        
def menu_caixa():
    pedidos_clientes.clear()
    contador_clientes=0
    while True:
        print("\n==== MENU DO CAIXA ====")
        print("1 - Iniciar novo atendimento")
        print("2 - Fechar o caixa")

        try:
            escolha = int(input("Escolha sua opção: "))

            if escolha == 1:
                contador_clientes+=1
                print(f"Cliente {contador_clientes}")
                menu_cliente(produtos=produtos, produtos_carrinho=produtos_carrinho)

            elif escolha == 2:
                total_vendas = 0
                for indice, total in enumerate(pedidos_clientes, start=1):
                    print(f"Cliente {indice}: R$ {total:.2f}")
                    total_vendas += total
                break

            else:
                print("Opção inválida. Digite 1 ou 2.")

        except Exception as e:
            print(f"Ocorreu um erro: {e}")
            
produtos = ler_produtos_csv('produtos.csv')

produtos_carrinho = []

pedidos_clientes = []
 
menu_caixa()


        

