idade_md = 0
qnt_m = 0
qnt_f = 0
idade_m = 0
idade_f = 0
for i in range(5):
    sexo = input ("qual seu sexo(Feminino, masculino): ")
    idade = int(input("qual a sua idade: "))
    if sexo == "feminino":
        qnt_f += 1
        idade_f += idade
    elif sexo ==  "masculino":
        qnt_m +=1
        idade_m += idade
    else:
        print("Genero não indentificado")
if idade_m > 0:
    mdm=idade_m
    mdf=idade_f/qnt_f
    idade_md=(idade_m + idade_f)/5
elif idade_f >0:
    mdf=idade_f
    mdm=idade_m/qnt_m
    idade_md=(idade_m + idade_f)/5
else:
    mdm=idade_m/qnt_m
    mdf=idade_f/qnt_f
    idade_md=(idade_m + idade_f)/5
    print(f"media da mulheres{mdf}")
    print(f"Media dos homens{mdm}")
    print(f"Media do grupo{idade_md}")