nova = []
while True:
   pala= str(input("Digite uma palavra ou 0 para sair:"))
   if pala=="0":
      break
   nova.append(pala)
verif = str(input("Qual palavra você desejaverificar?"))
qnt = nova.count(verif)
print(f"Esta palavra aparece: {qnt}")
print(nova)