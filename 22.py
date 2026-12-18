a=14
b=29

if a<b:
	print(a,"é menor que",b)
elif a>b:
	print(a,"é maior que",b)
elif a==b:
    print(a,"é igual a ",b)
else:
    print("Valores não informados")


#TUPLAS
coordenadas=(-19.9167, -43.9345)
print("\nTuplas",coordenadas)
print("Acessando elementos- ","\ncoordenadas[0]: ",coordenadas[0])
print("coordenadas[1]: ",coordenadas[1])
latitude, longitude = coordenadas
print("Latitude: ",latitude)
print("Longitude",longitude)

#conta quantas vezes o mesmo número aparece
numeros = (1, 2, 3, 2, 2, 4)
print("\nNúmeros = (1, 2, 3, 2, 2, 4)\nQuantas vezes o número 2 aparece? \nResposta:",numeros.count(2))

#retorna a posição do índice de um valor
numeros = (1, 2, 3, 2, 2, 4)
#numero=([0],[1],[2],[3],[4],[5])
print("\nEm qual posição/índice está o numero 3? \nResposta: [",numeros.index(3),"]")

aluno = { "nome": "Carlos", "idade": 18, "curso": "Informática" }
print(aluno)
aluno = {"nome": "Carlos", "idade": 18, "curso": "Informática"}
print(aluno["nome"])
print(aluno["idade"])
aluno = {"nome": "Carlos", "idade": 18, "curso": "Informática"}
aluno["idade"] = 19
print(aluno)
aluno = {"nome": "Carlos", "idade": 18}
aluno["curso"] = "Informática"
print(aluno)
aluno={"nome":"Carlos","idade":18,"curso":"informatica"}
print(aluno["nome"])
aluno = {"nome": "Carlos", "idade": 18, "curso": "Informática"}
x=aluno.pop
aluno.pop("curso")
print(aluno)
print("\nAppend")
aluno_dicionario=[{"nome":"Davi","idade":"16"}]
print(aluno_dicionario[0]["nome"])
dados={"nome":"João","idade":"20"}
aluno_dicionario.append(dados)
print(aluno_dicionario)