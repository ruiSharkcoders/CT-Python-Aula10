
'''Crie um programa que funcione como uma calculadora básica interativa, executando operações de adição,
 subtração, divisão e multiplicação. O programa deve:

Apresentar um menu de opções: 0-Sair, 1-Soma, 2-Subtrair, 3-Dividir, 4-Multiplicar.

Solicitar ao utilizador que escolha uma operação.

Se a escolha for diferente de 0, solicitar dois valores inteiros, Valor A e Valor B.

Executar a operação escolhida e imprimir o resultado.

Continuar a apresentar o menu em loop até que o utilizador escolha a opção 0 (Sair).

Resposta Esperada (Exemplo de Execução):

0 - Sair 1 - Soma 2 - Subtrair 3 - Dividir 4 - Multiplicar 5 - Soma3n

Qual sua escolha? 3

Entre com os valor A: 10 Entre com os valor B: 2 O resultado da divisão é 5.0

0 - Sair 1 - Soma 2 - Subtrair 3 - Dividir 4 - Multiplicar 5 - Soma3n

Qual sua escolha? 0'''
































def soma(a,b):
    r = a+b
    print('O resultado da soma é',r)


def sub():
    r = x-y
    print('O resultado da subtração é', r)


def div():
    r = x/y
    print('O resultado da divisão é', r)


def mult():
    r = x*y
    print('O resultado da multiplicação é', r)


while True:
    print()
    print(' 0 - Sair\n 1 - Soma\n 2 - Subtrair\n 3 - Dividir\n 4 - Multiplicar\n 5 - Soma3n')
    print()
    escolha = int(input('Qual sua escolha? '))
    print()
    if escolha==0:
        break
    elif escolha!=0:
        x = int(input('Entre com os valor A: '))
        y = int(input('Entre com os valor B: '))
        if escolha==1:
            soma(x,y)
        elif escolha==2:
            sub()
        elif escolha==3:
            div()
        elif escolha==4:
            mult()