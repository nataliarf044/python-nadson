from operator import truediv

print('Questão 1 – Operações Matemáticas')
a=20
b=6
print(a,'+',b,'=',a+b)
print(a,'-',b,'=',a-b)
print(a,'*',b,'=',a*b)
print(a,'/',b,'=',a/b)
print(a,'%',b,'=',a%b)
print(a,'**',b,'=',a**b)
print(a,'//',b,'=',a//b)

print('\nQuestão 2 – Operadores de Atribuição')
print('Número inicial = 10')
num=10
num=num+5
print('Adicionar 5 ao número:',num)
num=num*2
print('Multiplicar o resultado por 2:',num)
num=num-10
print('Subtrair 10:',num)
num=num/5
print('Dividir o resultado por 5:',num)

print('\nQuestão 3 – Operadores de Comparação')
idade1 =18
idade2=25
if idade1<idade2:
	print(idade1,"é menor que",idade2)
elif idade1>idade2:
	print(idade1,"é maior que",idade2)
elif idade1==idade2:
    print(idade1,"é igual a ",idade2)
elif idade1!=idade2:
    print(idade1,"é diferente de", idade2)
else:
    print("Idades não informadas")
print('\nQuestão 4 – Operadores Lógicos')
idade=20
tem_carteira = True
print("idade=20 \ntem_carteira = True")
if idade>=18 and tem_carteira==True:
    print("Maior de idade e tem carteira")
elif idade<18 or tem_carteira==True:
    print("Menor de idade mas tem carteira")
elif idade>=18 and not(tem_carteira==True):
    print("Não tem carteira")
else:
    print("Valores não informados")

print("\nQuestão 5 – Operador in")
frutas=['maça','banana','laranja','uva']
print("Banana esta na lista?")
print('banana' in frutas)
print("Abacaxi está na lista?")
print('abacaxi' in frutas)
print("Uva não está na lista?")
print('uva' not in frutas)

print("\nQuestão 6 – Operadores Bit a Bit: AND")
a=12
b=10
print("Sendo a=12 AND(&) b=10 o resultado é :",a&b)
print("12 em binário:",bin(12))
print("10 em binário:",bin(10))

print("Explicação: \n1 e 0 = 0 \n0 e 0 = 0 \n1 e 1 = 1")
print("\n")

print("\nQuestão 7 – Operador Bit a Bit: OR")
a=12
b=10
print("Valor de a = 12 OR(|) b = 10 o resultado é:",a|b)
print("12 em binário:",bin(12))
print("10 em binário:",bin(10))
print("Explicação: \n1 e 0 = 1 \n0 e 0 = 0 \n1 e 1 = 1")
print("\n")

print("\nQuestão 8 – Operador Bit a Bit: XOR")
a=5
b=2
print("Valor de a = 5 OR(|) b = 2 o resultado é:",a^b)
print("5 em binário:",bin(5))
print("2 em binário: ",bin(2))
print("Explicação: \n1 e 0 = 1 \n0 e 0 = 0 \n1 e 1 = 0")
print("\n")

print("Questão 9 – Operadores ~, << e >>")
numero=16
print(~numero)
print(numero << 1)
print(numero >> 1)