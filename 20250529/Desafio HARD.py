altura = float(input("Digite a altura em centímetros"))
largura = float(input("Digite a largura em centímetros"))
comprimento = float(input("Digite o comprimento em centímetros"))
consumo = float(input("Qual o consumo médio diario(em litros/dia):"))
capacidade = (altura * largura * comprimento) /1000
autonomia = capacidade / consumo
if autonomia < 2:
    print(f"Seu consumo é elevado, sua autonomia é de{autonomia}")
elif autonomia >= 2 and autonomia <= 7:
    print(f"Agora seu consumo é moderado, sua autonomia é de{autonomia}")
else:
    print(f"Agora seu consumo é reduzido, a sua autonomia é de{autonomia}")    