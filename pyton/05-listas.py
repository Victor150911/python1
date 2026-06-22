frutas = ["melancia","uva","Maça"]
print(frutas[1])
 
#retornando demais elementos no seu index
print(frutas[0])
print(frutas[2])
 
#modificando
frutas[1] = "laranja"
print(frutas)

#adicionando itens 
frutas.append("pêra")
print(frutas)

#adicionando no começo da lista
frutas.insert(0, "abacaxi")
print(frutas)

#remova itens
frutas.remove("Maça") 
print(frutas)

#tamanho da lista
numeros = [1, 2, 3, 4]
print(len(numeros))

#ordenar
numeros.sort()
print(numeros)

#inverte
numeros.reverse()
print(numeros)

#verifique se existe
print(2 in numeros)

#adicionando vários elementos
numeros = [10, 20, 30] + numeros
print(numeros)

#percorrer com for
for n in numeros:
    print(n)