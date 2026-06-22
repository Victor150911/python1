# 1. Função sem parâmetros (void)

def saudacao_simples():

    print("Olá, tudo bem?")
 
# Chamando a função

saudacao_simples()
 
 
# 2. Função com parâmetro

def saudacao_nome(nome):

    print("Olá, " + nome)
 
# Acessando a função com argumento

saudacao_nome("Victor")
 
 
# 3. Função de retorno

def soma(a, b):

    return a + b
 
resultado = soma(5, 3)

print("O resultado da soma é:", resultado)
 
 
# 4. Tratamento de erro

try:

    numero = int(input("Digite um número: "))

    print("Você digitou o número:", numero)

except ValueError:

    print("Você digitou algo inválido!")

#Try e Except usando Else e finally juntos
try:
     numero = float(input("Digite um novo número:"))
except ValueError:
    print("Erro: entrada inválida") 
else:
    print("você digitou:", numero)
finally:
    print("Programa finalizado")  

#Exemplo de função com try e except
def dividir(a, b):
    try:
        return a/b
    except ZeroDivisionError:
         return "Erro: divisão por zero"
    
print(dividir(10, 2))
print(dividir(23, 0))

#entrada do usuário
a = float(input("Digite o primerio número: "))
b = float(input("Digite o segundo número: "))
print(dividir(a, b))

