# 22) Faça um programa que imprima os números ímpares de 0 a 50;

print() #pular linha
print() #pular linha

print("|********************************************************************************************************|")
print("|               Faça um programa que imprima os números ímpares de 0 a 50                                |")
print("|                                        Versão 1.0 - 2026                                               |")
print("|********************************************************************************************************|")

print() #pular linha
print() #pular linha


# Entrada
# Processamento
for x in range (1, 51, 2) :
 # imprime os números de 2 em 2 começando pelo úmero 1

# Saída
    print(f" O Número total é: {x}")


# variação da mesma solução:
for x in range(0, 51) :
    # se o número for impar imprime se não vai pro próximo se não vai pro próximo sem imprimir
    if x % 2 == 1 :
        print (F"Número ímpar: {x}")

# todo número módulo de 2 ou 0 (par)  ou é 1(impar)


print() #pular linha
print() #pular linha
print( " Fim do Programa " )
