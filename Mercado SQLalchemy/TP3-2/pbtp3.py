from tabulate import tabulate
import sqlite3
import os

def conectar():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    caminho_db = os.path.join(base_dir, "mercado.db")
    return sqlite3.connect(caminho_db)

def inicializar_bd():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            estoque INTEGER NOT NULL,
            preco REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def adicionar_produto_carrinho(produtos_carrinho):
    conn = conectar()
    cursor = conn.cursor()
    try:
        id_produto = int(input("Digite o id do produto a ser adicionado: "))
        qtd_produto = int(input("Digite a quantidade de unidades do produto: "))
    except ValueError:
        conn.close()
        print("Erro: digite números válidos.")
        return
    if qtd_produto<=0:
        conn.close()
        print("quantidade de produtos não pode ser menor que 1.")
        return
    cursor.execute("SELECT id, nome, estoque, preco FROM produtos WHERE id = ?;", (id_produto,))
    produto = cursor.fetchone()
    conn.close()

    if produto is None:
        print("Erro: produto não cadastrado.")
        return
    
    id, nome, estoque, preco = produto

    if qtd_produto>estoque:
        print("Estoque insuficiente.")
        return

    preco_total_item = preco * qtd_produto
    
    produtos_carrinho.append([id, nome, estoque, preco, qtd_produto, preco_total_item])
   
def atualizar_estoque(produtos_carrinho):
    conn = conectar()
    cursor = conn.cursor()
    for item in produtos_carrinho:
        estoque_atualizado = item[2] - item[4]
        cursor.execute("UPDATE produtos SET estoque = ? WHERE id = ?;", (estoque_atualizado, item[0]))
        item[2]= estoque_atualizado
    conn.commit()
    conn.close()
        
def gerar_nota_fiscal(produtos_carrinho):
    tabela = []
    total_geral = 0
    total_itens = 0

    for item_carrinho in produtos_carrinho:
        qtd = item_carrinho[4]
        nome = item_carrinho[1]
        preco = item_carrinho[3]
        total_item = item_carrinho[5]
        tabela.append([nome, qtd, f"R$ {preco:.2f}", f"R$ {total_item:.2f}"])
        total_geral += total_item
        total_itens += qtd

    pedidos_clientes.append(total_geral)

    print("=== NOTA FISCAL ===")
    print(tabulate(tabela, headers=["Produto", "Quantidade", "Preço", "Total"], tablefmt="grid"))
    print(f"Número total de itens: {total_itens}")
    print(f"Valor total da compra: R$ {total_geral:.2f}\n")

def menu_cliente(produtos_carrinho):
    produtos_carrinho.clear()
    while True:
        try:
            print("1 - Adicionar produto")
            print("2 - Finalizar atendimento")
            escolha = int(input("Escolha uma opção: "))
            if escolha == 1:
                adicionar_produto_carrinho(produtos_carrinho)
            elif escolha == 2:
                atualizar_estoque(produtos_carrinho)
                gerar_nota_fiscal(produtos_carrinho)
                print("Finalizando atendimento.")
                return
        except Exception as e:
            print(f"Ocorreu um erro: {e}")
        
def menu_caixa():
    inicializar_bd()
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
                menu_cliente(produtos_carrinho=produtos_carrinho)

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

produtos_carrinho = []

pedidos_clientes = []
 
menu_caixa()


