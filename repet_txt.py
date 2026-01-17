# Agora vamos solicitar uma string e um numero inteiro como entrada. 
# Depois teremos que retornar a string repetida o numero de vezes informado.

texto = input("Digite uma string: ")
num = int(input("Digite um numero inteiro: "))  

resultado = (texto + ' ') * num
print(f"A string repetida {num} vezes é: {resultado}")
