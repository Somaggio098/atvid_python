nome = str(input("digite seu nome"))
idade = int(input("digite sua idade"))
tem_carteira = str(input("Você possui CNH"))
veiculo = str(input("Você possui algum veiculo(Carro,Moto...)?:"))
if idade >= 18:
    if tem_carteira  == "sim":
       if veiculo == "sim":
        print("Pode dirigir")
       else:
          print("Você precisa de veiculo")
    else:
        print("Precisa tirar sua CNH")
else:
    print("Você precisa ser maior de de idade")
