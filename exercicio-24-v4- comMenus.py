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


print(" Escolha uma opção: ")
print("\ t1) soma total ")
print("\ t2) Tabuada")
opcao = int(input("Opção: ")) # captura a opção que o usuário selecionar.

if opcao == 1 :
    print(" Você escolhe a opção 1soma ")
    total = 0
    for x in range(1, 3) :
        n = int(input(" Digite um número: ")) #7

        total = total = n
    print(f"soma total {total}")

else :
    print(" Você escolheu a opção 2 tabuada ")
    print() #pular linha
    print() #pular linha

    for tabuada in range(1, 11) :
        print(f" Tabuada do {tabuada}")

    for i in range(1, 11):
        print(f"{tabuada} x {i} = {tabuada * i}")
    print()
   



print() #pular linha
print() #pular linha
print( "Fim do Program")
