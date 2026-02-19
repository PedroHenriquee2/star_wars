import json
import os

ARQUIVO = "planetas.json"


def carregar():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r") as f:
        return json.load(f)


def salvar(planetas):
    with open(ARQUIVO, "w") as f:
        json.dump(planetas, f, indent=4)


def cadastrar():
    planetas = carregar()

    print("\n--- CADASTRAR PLANETA ---")
    nome = input("Nome: ").title()
    clima = input("Clima: ").capitalize()
    populacao = int(input("População (número inteiro): "))
    forca = input("Presença da Força? (s/n): ").lower() == "s"

    planeta = {
        "nome": nome,
        "clima": clima,
        "populacao": populacao,
        "forca": forca
    }

    planetas.append(planeta)
    salvar(planetas)

    print("✔ Planeta cadastrado!\n")


def listar():
    planetas = carregar()

    print("\n--- LISTA DE PLANETAS ---")
    if not planetas:
        print("Nenhum planeta cadastrado.")
        return

    for i, p in enumerate(planetas, 1):
        status_forca = "Sensível à Força" if p["forca"] else "Comum"
        print(f"{i}) {p['nome']} | Clima: {p['clima']} | População: {p['populacao']} | {status_forca}")


def buscar():
    planetas = carregar()
    termo = input("\nBuscar por nome (parte do nome): ").lower()

    resultados = [p for p in planetas if termo in p["nome"].lower()]

    print("\n--- RESULTADOS DA BUSCA ---")
    if not resultados:
        print("Nenhum planeta encontrado.")
        return

    for p in resultados:
        print(f"{p['nome']} - Clima: {p['clima']} - População: {p['populacao']}")


def filtrar_clima():
    planetas = carregar()
    clima = input("\nFiltrar por clima: ").capitalize()

    filtrados = [p for p in planetas if p["clima"] == clima]

    print(f"\n--- PLANETAS COM CLIMA {clima.upper()} ---")
    if not filtrados:
        print("Nenhum planeta com esse clima.")
        return

    for p in filtrados:
        print(f"{p['nome']} - População: {p['populacao']}")


def filtrar_forca():
    planetas = carregar()
    filtrados = [p for p in planetas if p["forca"]]

    print("\n--- PLANETAS SENSÍVEIS À FORÇA ---")
    if not filtrados:
        print("Nenhum planeta com presença da Força.")
        return

    for p in filtrados:
        print(f"{p['nome']} - População: {p['populacao']}")


def atualizar():
    planetas = carregar()
    listar()

    if not planetas:
        return

    idx = int(input("\nNúmero do planeta para atualizar: ")) - 1

    if idx < 0 or idx >= len(planetas):
        print("Índice inválido.")
        return

    novo_nome = input("Novo nome (enter para manter): ").title()
    novo_clima = input("Novo clima (enter para manter): ").capitalize()
    nova_pop = input("Nova população (enter para manter): ")
    nova_forca = input("Presença da força (s/n/enter): ").lower()

    if novo_nome:
        planetas[idx]["nome"] = novo_nome
    if novo_clima:
        planetas[idx]["clima"] = novo_clima
    if nova_pop:
        planetas[idx]["populacao"] = int(nova_pop)
    if nova_forca in ["s", "n"]:
        planetas[idx]["forca"] = nova_forca == "s"

    salvar(planetas)
    print("✔ Dados atualizados!\n")


def remover():
    planetas = carregar()
    listar()

    if not planetas:
        return

    idx = int(input("\nNúmero para remover: ")) - 1

    if idx < 0 or idx >= len(planetas):
        print("Índice inválido.")
        return

    removido = planetas.pop(idx)
    salvar(planetas)
    print(f"✔ Planeta {removido['nome']} removido!")


def relatorio():
    planetas = carregar()

    print("\n--- RELATÓRIO GERAL ---")
    if not planetas:
        print("Nenhum dado disponível.")
        return

    mais_populoso = max(planetas, key=lambda p: p["populacao"])

    climas = {}
    for p in planetas:
        climas.setdefault(p["clima"], []).append(p)

    print(f"Planeta mais populoso: {mais_populoso['nome']} ({mais_populoso['populacao']})")

    print("\nMédia populacional por clima:")
    for clima, lista in climas.items():
        media = sum(p["populacao"] for p in lista) / len(lista)
        print(f" - {clima}: {media:.1f}")

    total = len(planetas)
    com_forca = len([p for p in planetas if p["forca"]])
    porcentagem = (com_forca / total) * 100

    print(f"\nPlanetas sensíveis à força: {porcentagem:.1f}% do total")


def menu():
    while True:
        print("""
===== STAR WARS DATA SYSTEM =====
1) Cadastrar planeta
2) Listar planetas
3) Buscar por nome
4) Filtrar por clima
5) Filtrar presença da Força
6) Atualizar planeta
7) Remover planeta
8) Relatório completo
9) Sair
""")

        op = input("Escolha: ")

        if op == "1":
            cadastrar()
        elif op == "2":
            listar()
        elif op == "3":
            buscar()
        elif op == "4":
            filtrar_clima()
        elif op == "5":
            filtrar_forca()
        elif op == "6":
            atualizar()
        elif op == "7":
            remover()
        elif op == "8":
            relatorio()
        elif op == "9":
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida.")


menu()
