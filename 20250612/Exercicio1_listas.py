nova=[]
soma=0
maior=0
menor=999999
mult=1
while True:
    num= int(input("Digite um numero inteiro(0 para sair)"))
    if num==0:
        break
    nova.append(num)
    soma= soma+num
    if num > maior:
        maior = num
    if num < menor:
        menor = num
        mult= mult*num
print(f"{nova}")
print(f"a soma é{soma}")
print(f"a soma do mult é {mult}")
print(f"Seu maior numero é {maior}, o menor numero é {menor}")
