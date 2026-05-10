# version with the arrays with the cards and an OOP aproach
# never finished

# date: 03/05 ~ 29/08/2025 


import random
import time

cartas = [
    "A♥", "2♥", "3♥", "4♥", "5♥", "6♥", "7♥", "8♥", "9♥", "10♥", "J♥", "Q♥", "K♥",
    "A♦", "2♦", "3♦", "4♦", "5♦", "6♦", "7♦", "8♦", "9♦", "10♦", "J♦", "Q♦", "K♦",
    "A♠", "2♠", "3♠", "4♠", "5♠", "6♠", "7♠", "8♠", "9♠", "10♠", "J♠", "Q♠", "K♠",
    "A♣", "2♣", "3♣", "4♣", "5♣", "6♣", "7♣", "8♣", "9♣", "10♣", "J♣", "Q♣", "K♣"
]

blackjack = False

usadas = [] 
j1total = []
j2total = [] 
j1cartas = [] 
j2cartas = []


dif = random.randint(1, 3)
    
if dif == 1:
    dif = 18
elif dif == 2:
     dif = 19
else:
     dif = 20


def escolher(j):

    carta = random.choice(cartas)
    while carta not in usadas:
        cartas.remove(carta) 
        usadas.append(carta)
        if j == 1:
            j1cartas.append(carta)
        elif j == 2:
            j2cartas.append(carta)

    num = carta[:-1]  # tira o naipe
    if num in ["J", "Q", "K"]:
        num = 10
        if j == 1:
            j1total.append(10)
            return carta
        elif j == 2:
            j2total.append(10)
        return carta
    elif num == "A":
        if blackjack == True:
            num = 11
            if j == 1:
                j1total.append(11)
                return carta
            elif j == 2:
                j2total.append(11)
                return carta
        else:
            num = 1
            if j == 1:
                j1total.append(1)
                return carta
            elif j == 2:
                j2total.append(1)
                return carta
    
            
    else:
        if j == 1:
            j1total.append(int(num))
            return carta
        elif j == 2:
            j2total.append(int(num))
            return carta
        
def esc():
    esc = input("\ndesistir ou continuar?: ")
    if esc == "d":
        decidir()
    else:
        time.sleep(0)
        

def cartanova(c,r):

    print("           rodada:",r)
    print(" ______   ")
    print(f"|{c:<6}|")
    print("| ____ |    você tirou:")
    print("||    ||      ",j1total[2])
    print("||____|| ")
    print("|______|")
    print("\nagora você tem:",sum(j1total))

    if sum(j1total) > 21:
        perdeu()
    else:
        esc()

def decidir():
    print(")")
    


def ganhou():
    print("G")

def perdeu():
    print("p")

    


def jogo(): 
    
    j1 = escolher(1)
    j2 = escolher(1)
    c1 = escolher(2)
    c2 = escolher(2)
    
    print(blackjack)
    print(dif)
    print(j2total)
    print(" ______     ______ ")
    print(f"|{j1:<6}|   |{j2:<6}|")
    print("| ____ |   | ____ |")
    print("||    ||   ||    ||")
    print("||____||   ||____||")
    print("|______|   |______|")
    print("\nTotal de:", sum(j1total))  

    if sum(j1total) == 21: 
        ganhou()
    elif sum(j2total) == 21:
        perdeu()
    elif sum(j2total) >= dif:
        decidir()
    else:
        j3 = escolher(1)
        cartanova(j3,1)
        print("seu oponente pega uma carta")
        c3 = escolher(2)
        if sum(j2total) >= dif:
            decidir()
        elif sum(j2total) >= 21:
            decidir()
        else:
            print("pegando outra carta")
            j4 = escolher(1)
            cartanova(j4,1)




         
      

def menu(): 

    print("\ncarregando...\n")
    time.sleep(2)
    print()    
    print(" ___________________")
    print("|                   |")
    print("| A                 |")
    print("| ♦ _____________   |")
    print("|  |   SUPER 21  |  |")
    print("|  |    ARCADE   |  |")
    print("|  |             |  |")
    print("|  |1 = Iniciar  |  |")
    print("|  |2 = Regras   |  |")
    print("|  |3 = Créditos |  |")
    print("|  |4 = Sair     |  |")
    print("|  |_____________|  |")
    print("|                 ♦ |")
    print("|                 Ɐ |")
    print("|___________________|\n")

    opcao = input("Digite um inteiro positivo: ")
    while not opcao.isdigit():
        opcao = input("Apenas dígitos, por favor: ")
        if opcao == 1:
            jogo()
            print("\ncarregando...")
            time.sleep(2)
        elif opcao == 2:
            jogo()
            print("\ncarregando...")
            time.sleep(2)
        elif opcao == 3:
            jogo()
            print("\ncarregando...")
            time.sleep(2)

            
           

        print(" ___________________")
        print("|                   |")
        print("| A                 |")
        print("| ♦ _____________   |")
        print("|  |             |  |")
        print("|  | MODO DE JOGO|  |")
        print("|  |             |  |")
        print("|  |1 = normal   |  |")
        print("|  |2 = jackblack|  |")
        print("|  |3 = voltar   |  |")
        print("|  |             |  |")
        print("|  |_____________|  |")
        print("|                 ♦ |")
        print("|                 Ɐ |")
        print("|___________________|\n")

        modo = input("\nselecione modo de jogo: ")
        if modo == "1":
            print("\nVocê escolheu o modo: normal")
            time.sleep(1)
            print("\ncarregando...")
            time.sleep(2)
            jogo()

        elif modo == "2":
            print("\nVocê escolheu o modo: blackjack")
            time.sleep(1)
            print("\ncarregando...")
            time.sleep(2)
            global blackjack
            blackjack = True
            jogo()

        else:
            menu()

    

menu()

