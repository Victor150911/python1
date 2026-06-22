import random

secreto = random.randint(1, 10)
palpite = int(input("Adivinhe um número entre 1 e 10: "))

if palpite == secreto:
    print("Você acertou! 🚀")
else:
    print(f"Errou! O número era {secreto}. 😢")


