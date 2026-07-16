print("====================================")
print("CONVERSOR DE CELSIUS PARA FAHRENHEIT")
print("====================================\n")

num = 1  # Vamo começar contando na cosnversão 1

while num <= 3:

    #indicar para o usuario quantas tentativas ainda ele tem
    print(f"--- Conversão {num} de 3 ---\n")
    
    # Pergunta a temperatura atual para o usuario 
    celsius = float(input("Qual a temperatura atual em Celsius? "))

    # Calculo dentro do loop
    fahrenheit = (celsius * 9 / 5) + 32

    # ele analisa o clima na entrada transformando celsius em fahrenheit da entrada do usuario
    if fahrenheit >= 104:
        print(f"Acima de {fahrenheit} é de matar, esta muito quente!")
    elif fahrenheit >= 95:
        print("Dia bom pra fritar ovo na calçada ")
    elif fahrenheit >= 86:
        print("\nTa quente")
    elif fahrenheit >= 60:
        print("\nDa pra pegar uma praia")
    elif fahrenheit >= 50:
        print("\nTa friozinho...")
    elif fahrenheit >= 32:
        print("Ta frio!")
    elif fahrenheit >= 14:
        print("Muito Frio!")
    elif fahrenheit >= -22:
        print("Tempo congelante")
    else: 
        print("\nEra do Gelo chegou")

    #  Mostra o resultado
    print(f"\nA temperatura {celsius} °C equivale a {fahrenheit:.2f} F\n")

    # impedir que tenha loop
    num = num + 1

# Informar ao usuario que encerrou
print("Você realizou 3 conversões. Programa encerrado!")