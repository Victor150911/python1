#comentário em uma linha

''' comentarios: auxiliam
a deixar
"anotações" no código fonte'''

# concatenação
print('Boas vindas a aula de' + 'python!')

# interpolação
print('Olá {}' . format(input('Qual o seu nome? ')))

#tipo de dados em python - números (int , float, complex)
# Inteiro 
idade = 17
print(idade)

# Decimal (float)
altura = 1.78
print(altura)

# Número compléxo
numero_complexo = 2 + 3j
print(numero_complexo)

#texto(srt)
nome = "Victor Paié"
print(nome)

#booleano(bool)
ativo = True
print(ativo)

logado = False
print(logado)

#nemnhum valor (noneType)
valor = None
print(valor)

#Lista(list) mutável
frutas = ["maçã", "banana" , "uva" ]
print(frutas) 

#tuplas(tuple) imutável
cores = ("vermelho", "azul", "laranja")
print(cores)

#conjunto(set)
numeros ={1, 2 ,3 ,4}
print(numeros)

#Dicionário(dict) -> pares chave-valor
pessoa = {
    "nome": "Victor",
    "idade": 17
}
print(pessoa)


'''Pyton não tem constantes 
verdadeiras , mas usamos umas convenção
para indicar que um valor não deve ser alterado.'''
PI = 3.14159
GRAVIDADE = 9.8

print("O valor de PI é", PI , "\nO valor de Gravidade é", GRAVIDADE)
