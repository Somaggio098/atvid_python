opcao = "editar"
match opcao:
    case "novo":
     print("criar novo arquivo")
    case "abrir":
     print("Abrir arquivo existente")
    case "editar":
     print("editar arquivo")
    case _:
     print("Opcao invalidade")