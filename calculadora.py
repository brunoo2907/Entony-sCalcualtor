import time

def somar(x, y):
    return x + y

def subtrair(x, y):
    return x - y

def multiplicar(x, y):
    return x * y

def dividir(x, y):
    if y == 0:
        return "Pode dividir por zero não man!."
    return x / y

def calculadora():
    print("--- Bem-vindo à Entony's Calculator! ---")
    
    while True:
        print("\nEscolha a operação:")
        print("1. Soma (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (*)")
        print("4. Divisão (/)")
        print("5. Sair")
        
        escolha = input("Digite a opção (1/2/3/4/5): ")
        
        if escolha == '5':
            print("Obrigado por usar a Entony's Calculator! Até logo.")
            break
            
        if escolha in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Só pode digitar número, meu patrão!.")
                continue
            
            if escolha == '1':
                print(f"Resultado: {num1} + {num2} = {somar(num1, num2)}")
            elif escolha == '2':
                print(f"Resultado: {num1} - {num2} = {subtrair(num1, num2)}")
            elif escolha == '3':
                print(f"Resultado: {num1} * {num2} = {multiplicar(num1, num2)}")
            elif escolha == '4':
                print(f"Resultado: {num1} / {num2} = {dividir(num1, num2)}")
        else:
            print("Opção inválida! Tente novamente.")

        time.sleep(2)

if __name__ == "__main__":
    calculadora()