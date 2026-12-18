estoque_jogo=[]
nome_jogo=" "
x=0
while nome_jogo!="parar":
    nome_jogo=input("Qual o jogo?")
    plataforma=input("Qual a plataforma?")
    preco=float (input("Preço"))
    info={"Nome":nome_jogo,"Plataforma":plataforma,"Preço":preco}

    estoque_jogo.append(info)
    x+=1
    print("Quantidade de jogos cadastrados:",x)
    print(estoque_jogo)