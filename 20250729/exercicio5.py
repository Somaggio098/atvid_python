from datetime import datetime

def registrar_presenca():
    nome = input("Nome do aluno: ")
    agora = datetime.now()
    data_hora = str(agora)

    with open("presencas.txt", "a") as arquivo:
        arquivo.write(nome + " - " + data_hora + "\n")

    print("Presença registrada.\n")

def ver_presencas():
    print("\n--- Lista de Presença ---")
    try:
        with open("presencas.txt", "r") as arquivo:
            conteudo = arquivo.read()
            if conteudo.strip() == "":
                print("Nenhum aluno registrou presença ainda.")
            else:
                print(conteudo)
    except FileNotFoundError:
        print("Ainda não existe nenhuma presença registrada.")

while True:
    print("=== Sistema de Presença ===")
    print("[1] Registrar presença")
    print("[2] Ver lista de presença")
    print("[0] Sair")
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        registrar_presenca()
    elif escolha == "2":
        ver_presencas()
    elif escolha == "0":
        print("Encerrando o sistema...")
        break
    else:
        print("Opção inválida. Tente de novo.\n")