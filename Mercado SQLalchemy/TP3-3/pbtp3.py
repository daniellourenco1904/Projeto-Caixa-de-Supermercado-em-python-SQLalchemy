from tabulate import tabulate
from sqlalchemy import create_engine, Column, DECIMAL, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

engine = create_engine('mysql+pymysql://root:22085993@localhost/mercado')

Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()

class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key = True)
    nome = Column(String(100), nullable=False)
    estoque = Column(Integer, nullable=False)
    preco = Column(DECIMAL(10, 2), nullable=False)

    def __repr__(self):
        return f"<Product(name={self.nome}, stock={self.estoque}, price={self.preco})>"
    
Base.metadata.create_all(engine)

def adicionar_produto_carrinho(produtos_carrinho):
    try:
        id_produto = int(input("Digite o id do produto a ser adicionado: "))
        qtd_produto = int(input("Digite a quantidade de unidades do produto: "))
    except ValueError:
        print("Erro: digite números válidos.")
        return
    if qtd_produto<=0:
        print("quantidade de produtos não pode ser menor que 1.")
        return
    produto = session.query(Produto).filter_by(id=id_produto).first()

    if produto is None:
        print("Erro: produto não cadastrado.")
        return

    if qtd_produto>produto.estoque:
        print("Estoque insuficiente.")
        return

    preco_total_item = produto.preco * qtd_produto
    
    produtos_carrinho.append([produto, qtd_produto, preco_total_item])
    print(f"{produto.nome} adicionado ao carrinho!")
   
def atualizar_estoque(produtos_carrinho):
    for item in produtos_carrinho:
        item[0].estoque -= item[1]
    session.commit()
        
def gerar_nota_fiscal(produtos_carrinho):
    tabela = []
    total_geral = 0
    total_itens = 0

    for item in produtos_carrinho:
        produto = item[0]
        qtd = item[1]
        total_item = item[2]
        tabela.append([produto.nome, qtd, f"R$ {produto.preco:.2f}", f"R$ {total_item:.2f}"])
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
                menu_cliente(produtos_carrinho)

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
    session.close()

produtos_carrinho = []

pedidos_clientes = []
 
menu_caixa()


