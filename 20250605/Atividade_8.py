soma = 0
maior = 0
menor = 999999
for i in range(7):
    num = int(input("Digite um valor: "))
    if num > maior :
        maior = num 
    if num < menor :
        menor = num
    soma += num
print("o maior valor foi {}".format(maior))
print("o menor numero {}".format(menor))
print("a media dos valores foi{}".format(soma/7))