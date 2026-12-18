idade = 18
x= 'Maior de idade' if idade >=18 else 'Menor de idade'
print(x)
print('\n')
print('\n')

frutas = ['Maçã', "Banana", "Laranja", "Uva"]
print(frutas)
print('\n')
print('\n')

frutas = ["Maçã", "Banana"]
frutas.append("Uva")
print(frutas)
frutas.append("Laranja")
print(frutas)
frutas.append("Jaca")
print(frutas)

print('\n')
print('\n')

frutas = ["Maçã", "Banana"]
frutas.extend(["Uva", "Manga"])
print(frutas)
frutas.extend(["Melancia", "Mamão"])
print(frutas)
print('\n')
print('\n')

frutas = ["Maçã", "Banana", "Laranja"]
frutas.remove("Banana")
print(frutas)

print('\n')
print('\n')
frutas = ["Maçã", "Banana", "Laranja"]
print("Banana" in frutas)
print("Uva" in frutas)