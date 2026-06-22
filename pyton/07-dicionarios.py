pessoa = {
    "nome": "Victor",
    "idade": 16
}

print(pessoa)
print(pessoa["nome"])

#alterando valores 
pessoa["idade"] = 17
print(pessoa)

#adicionando novo dado
pessoa["cidade"] = "Márilia"
print(pessoa)

#removendo
del pessoa["idade"]
print(pessoa)

pessoaNova = {
    "primeironome": "Bernado",
    "idade": 8
}

#ver chaves
print(pessoaNova.keys())

#ver valores 
print(pessoaNova.values())

#ver chave e valor 
print(pessoaNova.items())

#verificar se chave existe
print("nome" in pessoaNova)
print("primeironome" in pessoaNova)

#usaar get
print(pessoaNova.get("primeironome"))

#pecorrer 
for chave, valor in pessoaNova.items():
    print(chave, ":", valor)
    