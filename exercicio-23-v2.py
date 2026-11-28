# Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário.

print() #pular linha
print() #pular linha

print("|********************************************************************************************************|")
print("|     Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário.       |")
print("|                                        Versão 1.0 - 2026                                               |")
print("|********************************************************************************************************|")

print() #pular linha
print() #pular linha

#Entrada
numero = int( input("Digite um número: ")) # exemplo 2

# Processamento/Saída

print(f"Tabuada do {numero}")


print()
for x in range(1, 11) :
    print(f"{numero} x {x} = {numero * x}")

    

print() #pular linha
print() #pular linha
print( "Fim do Program")


