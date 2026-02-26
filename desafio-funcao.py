'''
Criar funções com os requisitos:
Soma
Subtração
Multiplicação
Divisão

'''

def soma(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2
    

def mult(n1, n2):
    return n1 * n2


def div(n1, n2):
    return n1 / n2

def percent (n1, n3):
    return n3* n1 / 100


n1 = float(input("Olá,Digite o primeiro número:"))
n2 = float(input("Olá,Digite o segundo número:"))
n3 = float(input("Insira o valor do valor da porcentagem:"))



print("1-Somar",soma(n1, n2))
print("2- Subtrair", sub(n1, n2) )
print("3- Multiplicar", mult(n1, n2) )
print("4- Dividir", div(n1, n2))
print("5- Porcentagem:", n3, "% de", n1, percent (n1, n3))
