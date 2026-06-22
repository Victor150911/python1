#soma
num1 = input('Informe o primero número: ')
num2 = input('Informe o segundo número: ')

soma = int(num1) + int(num2)
subtracao = int(num1) - int(num2)
divisao = int(num1) / int(num2)
moduloresto = int(num1) % int(num2)
multiplicacao = int(num1) * int(num2)
potenciacao = int(num1) ** int(num2)

print(soma)
print(subtracao)
print(divisao)
print(moduloresto)
print(multiplicacao)
print(potenciacao)

# o comando type retorna o tipo de variavel 
print(type(num1))
print(type(soma))

#Calculo área
lado1 = input('Informe o primerio lado: ')
lado2 = input('Infrome o segundo lado: ')

# o metódo isnumeric valida se uma variável é um numero inteiro
print('Lado1 é numerico?' , lado1.isnumeric())
print('Lado2 é numerico?' , lado2.isdecimal())

area = float(lado1) * float(lado2)
print('A area do quadrado é: {}' . format(area))

nomecompleto = input('Informe o seu nome completo: ')
# função len retorna a quantidade de caracteres de uma variavél
print('1. Quantidade de caracteres:', len(nomecompleto))

# metodos utilizados:
# upper = transforma um texto em maiusculo
# lower = transforma um texto em minusculo 
# capitalize = somente a primeira letra em maiusculo 
print('2. Nome em maiusculo:', nomecompleto.upper())
print('3. Nome em minusculo:', nomecompleto.lower())
print('4. Primeira letra em maiusculo:', nomecompleto.capitalize())

