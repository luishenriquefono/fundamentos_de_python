# Faça um programa que imprima na tela a tabuada do 1 ao 10

print() #pular linha
print() #pular linha

print("|********************************************************************************************************|")
print("|                Faça um programa que imprima na tela a tabuada de 1 ao 10                                |")
print("|                                        Versão 1.0 - 2026                                               |")
print("|********************************************************************************************************|")

print() #pular linha
print() #pular linha

#Entrada/Processamento/Saída
import os
os. system("cls" if os.name == "nt" else "clear")

print()
for tabuada in range(1, 11) :
    print (f" Tabuada do {tabuada}")

    for i in range(1, 11):
        print(f"{tabuada} x {i} = {tabuada * i}")
    print()


   


print() #pular linha
print() #pular linha
print( "Fim do Program")
