letra = (input("Digite uma letra")).lower()
vogal = ('a','e','i','o','u')
consoante = ['q','w','r','t','y','p','s','d','f','g','h','j','k','l','ç','z','x','c','v','b','n','m']
if letra in vogal:
    print("Essa letra é vogal")
elif letra in consoante:
    print("Essa letra é consoante")
else:
    print("Não é uma letra, é um simbolo")
