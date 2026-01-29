#soma, subtração, multiplicação, divisão
#menu para escolher uma operação
def menu():
    print("""
MENU:
[a] - somar
[s] - subtrair
[m] - multiplicar
[d] - dividir
[q] - sair
""")

def soma():
    valor_soma1 = float(input("Digite o primeiro valor: "));
    valor_soma2 = float(input("Digite o segundo valor: "));
    print ("Resultado da soma: ", valor_soma1 + valor_soma2);


def subtracao():
    valor_subtracao1 = float(input("Digite o primeiro valor: "));
    valor_subtracao2 = float(input("Digite o segundo valor: "));
    print ("Resultado da subtração: ", valor_subtracao1 - valor_subtracao2);

def multiplicacao():
    valor_multiplicacao1 = float(input("Digite o primeiro valor: "));
    valor_multiplicacao2 = float(input("Digite o segundo valor: "));
    print ("Resultado da multiplicação: ", valor_multiplicacao1 * valor_multiplicacao2);

def divisao():
    valor_divisao1 = float(input("Digite o primeiro valor: "));
    valor_divisao2 = float(input("Digite o segundo valor: "));
    print ("Resultado da divisão: ", valor_divisao1 / valor_divisao2);

def sair():
    print("Saindo do programa...")

menu()
opcao = input("Escolha uma opção: ")

if opcao == "a":
    soma()
elif opcao == "s":
    subtracao()
elif opcao == "m":
    multiplicacao()
elif opcao == "d":
    divisao()
elif opcao == "q":
    sair()
else:
    print("Opção inválida. Tente novamente.")
    