
# a little game that i made to test the use of arrays with the cards
# intead of random numbers (giving a little bit of reality)

# date: 16/04 ~ 10/05/2025

import random
contagem = 0

cartas = [
        "A♥", "2♥", "3♥", "4♥", "5♥", "6♥", "7♥", "8♥", "9♥", "10♥", "J♥", "Q♥", "K♥",
        "A♦", "2♦", "3♦", "4♦", "5♦", "6♦", "7♦", "8♦", "9♦", "10♦", "J♦", "Q♦", "K♦",
        "A♠", "2♠", "3♠", "4♠", "5♠", "6♠", "7♠", "8♠", "9♠", "10♠", "J♠", "Q♠", "K♠",
        "A♣", "2♣", "3♣", "4♣", "5♣", "6♣", "7♣", "8♣", "9♣", "10♣", "J♣", "Q♣", "K♣"
    ]

foi = []

def escolher():
    c1 = 0
    carta = random.choice(cartas)
    while carta not in foi:
        foi.append(carta)
        cartas.remove(carta)

        valor = carta[:-1]
        if valor == "A":
            return c1 == 1
        elif c1 == "J":
            c1 = 11
        elif c1 == "Q":
            c1 = 12
        elif c1 == "K":
            c1 = 13
        else:
            c1 = int(c1)

while True:

    c1 = escolher()
    c2 = escolher()


    print(contagem)
    print("você acha que a sua carta é maior ou menor que", c2,"?")

    escolha = input("\nMaior - 1/Menor - 2")
    if escolha == "1" and c1 > c2:
        contagem = contagem + 1
        print("Voce ganhou")
        

    elif escolha == "1" and c1 < c2:
        print("voce perdeu")
    elif escolha == "2" and c1 > c2:
        print("Voce perdeu")
    elif escolha == "2" and c1 > c2:
        contagem = contagem + 1
        print("voce ganhou")







