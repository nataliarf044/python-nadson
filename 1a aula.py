autor=[]
while True:
    print('======MENU======')
    print('1- Cadastrar')
    print('2- Consultar')
    print ('3- Excluir')
    print('4- Sair')
    print('=================')
    print('Escolha uma opção')

    opc=input("Opção:")
    match opc:
        case "1":
                print("++++Cadastre++++")
                autor.append(input("Autor:"))

        case "2":
                print("++++Consultar++++")
                print("Autor:",autor)
        case "3":
                print("++++Excluir++++")
                autor.remove(input("Autor:"))
        case "4":
                print("Sair")
                break
        case _:
                print("Não encontrado")

