import module
import random
import time, os

for n in module.logo.splitlines(): # função usada para imprimir linha por linha
    print(n)
    time.sleep(0.3)

# setup cartas e valores

valores = [2,3,4,5,6,7,8,9,10,10,10,10,1]

cartas = []

for i in module.cartas_icones:
    cartas.append(module.cartas_icones[i])

baralho = {
    "cartas":cartas,
    "valores":valores
}

pares = list(zip(baralho["cartas"],baralho["valores"]))

# setup jogadores

cards_dealer = []
cards_player = []
cartas_mostradas_p = []
cartas_mostradas_d = []

total_p = 0
total_d = 0

jogadores = { #objeto para guardar cartas e valores totais dos players 

    "dealer":cards_dealer,
    "player":cards_player,
    "total_player":total_p,
    "total_dealer":total_d,
}

# estilização
def bars():
    for n in range(103):
        print("=",end="")
       
# setup game

def verifica_pontuacao(mostrar):

    if jogadores["total_dealer"] < 21 and jogadores["total_player"] < 21 and mostrar == "s":
        

        if jogadores["total_player"] > jogadores["total_dealer"]:

            bars()
            print("\n PLAYER YOU WIN")
            bars()
        
        elif jogadores["total_dealer"] > jogadores["total_player"]:

            bars()
            print("\n DEALER YOU WIN")
            bars()

        else:

            bars()
            print("\n WE HAVE A DRAW")
            bars()

        return False
    
    if jogadores["total_dealer"] > 21 or jogadores["total_player"] > 21:

        if jogadores["total_player"] < jogadores["total_dealer"]:

            bars()
            print("\n PLAYER YOU WIN")
            bars()
        
        elif jogadores["total_dealer"] < jogadores["total_player"]:

            bars()
            print("\n DEALER YOU WIN")
            bars()

        else:

            bars()
            print("\n WE HAVE A DRAW")
            bars()

        return False

    return True
            

def choice_cards(total_d = total_d, total_p = total_p):

    ran_dealer = random.randint(0, len(pares) - 1)
    ran_player = random.randint(0, len(pares) - 1)

    cards_dealer.append(pares[ran_dealer]) # escolhendo cartas do dealer dentro ta lista de tuplas pares
    cards_player.append(pares[ran_player]) # escolhendo cartas do player dentro ta lista de tuplas pares

    carta, valor_p = jogadores["player"][-1]

    carta, valor_d = jogadores["dealer"][-1]


    jogadores["total_player"] += valor_p # somando pontuação total no player
    jogadores["total_dealer"] += valor_d # somando pontuação total no delaer

    for cards in baralho["cartas"]:
        
        os.system("cls")
        print(module.esc_carta)
        print("\n" + cards)
        time.sleep(1)
        os.system("cls")

    
    return total_d,total_p

def mostrar_mao():

    global n
    global cartas

    choice_cards()

    bars()

    # estilizar cartas

 
    cartas_estilizadas = [cartas.splitlines() for cartas, _ in jogadores["player"]]

    # Descobre quantas linhas cada carta tem (todas devem ter o mesmo tamanho)
    linhas = len(cartas_estilizadas[0])

    print("\nPLAYER CARDS -- >\n")
    for i in range(linhas):
        for carta in cartas_estilizadas:
            print(carta[i], end="  ")  # Dois espaços para separar cartas
        print()  # Quebra de linha no fim de cada linha horizontal


    #for n,i in enumerate(jogadores["player"]):
        #print(jogadores["player"][n][0], end= " ")

    print(f"\nTotal player --> ||| {jogadores['total_player']} |||")
    
    bars()

    cartas_estilizadas_d = [cartas.splitlines() for cartas, _ in jogadores["dealer"]]

    # Descobre quantas linhas cada carta tem (todas devem ter o mesmo tamanho)
    linhas = len(cartas_estilizadas_d[0])

    print("\nDEALER CARDS -- >\n")
    for i in range(linhas):
        for carta in cartas_estilizadas_d:
            print(carta[i], end="  ")  # Dois espaços para separar cartas
        print()  # Quebra de linha no fim de cada linha horizontal

    print(f"\nTotal dealer --> ||| {jogadores['total_dealer']} |||")
    bars()


    mostrar = input(" \n Do you wanna one more card? \n - 'y' - yes \n 's' - stop \n -->  ").lower()

 

    if verifica_pontuacao(mostrar=mostrar):

        mostrar_mao()

    else:
         verifica_pontuacao(mostrar=mostrar)




def game():

    while True:

        bars()
        esc = input("\n Do you wanna play the game: \n 'y' - yes \n 'n' - no \n --> ").lower()
        bars()

        if esc == 'n':
            break

        mostrar_mao()


game()

