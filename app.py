"""Aplicação simples de cadastro de produtos com persistência em JSON."""
import json
from pathlib import Path

ARQUIVO_DADOS = Path(__file__).with_name("produtos.json")


def carregar_produtos(caminho=ARQUIVO_DADOS):
    caminho = Path(caminho)
    if not caminho.exists():
        return []
    with caminho.open("r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def salvar_produtos(produtos, caminho=ARQUIVO_DADOS):
    caminho = Path(caminho)
    with caminho.open("w", encoding="utf-8") as arquivo:
        json.dump(produtos, arquivo, ensure_ascii=False, indent=2)


def cadastrar_produto(nome, preco, produtos=None, caminho=ARQUIVO_DADOS):
    if not nome or not nome.strip():
        raise ValueError("O nome do produto não pode ficar vazio.")
    if preco <= 0:
        raise ValueError("O preço deve ser maior que zero.")

    if produtos is None:
        produtos = carregar_produtos(caminho)

    proximo_id = max((p["id"] for p in produtos), default=0) + 1
    produto = {"id": proximo_id, "nome": nome.strip(), "preco": round(float(preco), 2)}
    produtos.append(produto)
    salvar_produtos(produtos, caminho)
    return produto


def listar_produtos(caminho=ARQUIVO_DADOS):
    return carregar_produtos(caminho)


def remover_produto(produto_id, caminho=ARQUIVO_DADOS):
    produtos = carregar_produtos(caminho)
    atualizados = [p for p in produtos if p["id"] != produto_id]
    if len(atualizados) == len(produtos):
        return False
    salvar_produtos(atualizados, caminho)
    return True


def menu():
    print("\n=== CADASTRO DE PRODUTOS ===")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Remover produto")
    print("0 - Sair")


def executar():
    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            try:
                nome = input("Nome: ")
                preco = float(input("Preço: ").replace(",", "."))
                produto = cadastrar_produto(nome, preco)
                print(f"Produto cadastrado! ID: {produto['id']}")
            except ValueError as erro:
                print(f"Não foi possível cadastrar: {erro}")
        elif opcao == "2":
            produtos = listar_produtos()
            if not produtos:
                print("Nenhum produto cadastrado.")
            for produto in produtos:
                print(f"ID {produto['id']} | {produto['nome']} | R$ {produto['preco']:.2f}")
        elif opcao == "3":
            try:
                produto_id = int(input("ID do produto para remover: "))
                if remover_produto(produto_id):
                    print("Produto removido.")
                else:
                    print("Produto não encontrado.")
            except ValueError:
                print("Informe um ID numérico válido.")
        elif opcao == "0":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    executar()
