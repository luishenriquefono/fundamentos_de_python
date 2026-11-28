# 22) Faça um programa que imprima os números ímpares de 0 a 50;

print() #pular linha
print() #pular linha

print("|********************************************************************************************************|")
print("|                    Faça um programa que imprima os números pares/ímpares                               |")
print("|                                        Versão 1.0 - 2026                                               |")
print("|********************************************************************************************************|")

print() #pular linha
print() #pular linha


# Entrada
# Processamento


# variação da mesma solução:
for x in range(0, 51) :
    # se o número for impar imprime se não vai pro próximo se não vai pro próximo sem imprimir
    if x % 2 == 1 :
        print (F"Número ímpar: {x}")
    else:
        print( f"Número {x} é ímpar")

# todo número módulo de 2 ou 0 (par)  ou é 1(impar)

print() #pular linha
print() #pular linha
print()
print( " Fim do Programa " )
