# Vamos solicitar como entrada dois numeros e depois vamos realizar uma operação simples entre eles.

num1 = float(input("Digite o primeiro numero: "))
operador = input("Digite a operacao (+, -, *, /): ")
num2 = float(input("Digite o segundo numero: "))        

if operador == '+':
    resultado = num1 + num2
elif operador == '-':
    resultado = num1 - num2
elif operador == '*':
    resultado = num1 * num2
elif operador == '/':
    if num2 != 0:
        resultado = num1 / num2
    else:
        resultado = "Erro: Divisao por zero!"
else:
    resultado = "Erro: Operacao invalida!"
print(f"O resultado da operacao é: {resultado}")