inicio = int (input("Informe o primeiro número :"))
fim = int (input("Infomre o número final: "))
salto= int (input("Informe o salto :"))
texto = "Caculo :"
soma = 0
for numero in range(inicio , fim , salto):
    soma = soma + numero
    texto = texto + str(numero)
    if numero > 50:
        texto = texto + "\nPassou de 50"
        break
    if numero != fim-1:
        texto = texto + "+"
print(f"{texto}")
print(f"soma : {soma}")