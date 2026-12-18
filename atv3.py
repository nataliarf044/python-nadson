print("\n1. Faça um programa que mostre os números de 1 a 10 usando for")
for i in range (1,11):
    print(i)

print("\n2. Faça um programa que mostre os números de 10 até 1 usando for.")
for i in range (10,0,-1):
    print(i)

print("\n3. Peça um número ao usuário e mostre a tabuada desse número de 1 a 10.")
x= int (input('Informe um número:'))
for i in range (1,11):
    print(i,"*",x,"=",i*x)

print("\n4. Faça um programa que mostre apenas os números pares de 0 a 20.")
for i in range (0,20,2):
    print(i)

print("\n5. Peça 5 nomes ao usuário e mostre todos os nomes digitados.")
nomes=[]
for i in range (0,5):
    nomes.append (input("Informe um nome"))
for nome in nomes:
    print(nomes)

print("\n6. Faça um programa que mostre os números de 1 a 10 usando while.")
x=1
while x<=10:
    print(x)
    x+=1
print("\n7. Faça um programa que peça números ao usuário até que ele digite o número 0.")
while True:
    num=int(input("Forneça um número -0- sair"))
    if num==0:
        break
#Resposta alternativa
#x=-1
#while x!=0:

print("\n8. Crie um programa que peça uma senha. Enquanto a senha estiver incorreta, o programa deve solicitar novamente. Considere a senha correta como 1234.")
senha =1000
while senha!=1234:
    senha=input("Digite uma senha:")

print("\n9. Faça um programa que peça números ao usuário e conte quantos números foram digitados. O programa deve parar quando o usuário digitar 0.")
while True:
    x=input("Informe um número:")
    i+=1
    if x==senha:
        break