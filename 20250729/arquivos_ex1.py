nome_do_arquivo = "20250729\\exemplo.txt"
with open(nome_do_arquivo, "w")as arquivo:
    arquivo.write("Hello,SESI!\n")
    arquivo.write("Segundo linha de texto.\n")




    with open(nome_do_arquivo, "a")as arquivo:
        arquivo.write("Linha adiconado ao final doarquivo.\n")




        with open(nome_do_arquivo, "r")as arquivo:
            conteudo = arquivo.read()


            print(conteudo)