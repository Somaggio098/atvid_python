while True:
    nome = input("Digite seu nome: ")
    senha = input("Digite sua senha: ")
    if nome == senha:
        print("A sua senha esta igual ao nome, digite novamente")
    else:
        print("A sua senha foi aceita")
        break
        