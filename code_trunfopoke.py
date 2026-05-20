# Super trunfo de pokemon!!!
#i0 nome
#i1 vida[0-100]
#i2 ataque[0-100]
#i3 defesa[0-100]       
#i4 velocidade[0-100]
baralho = [
    #base
    ["Pikachu",50,65,30,80],
    ["Charizard",75,90,65,75],
    ["Lucario",65,80,70,90],
    ["Gengar",50,90,60,80],
    ["Tyranitar",70,65,100,45],
    ["Greninja",60,85,55,95],
    ["Snorlax",100,60,80,30],
    ["Crobat",45,70,50,100],
    ["Caterpie",45,30,35,50],
    ["Zigzagoon",60,60,60,60],
    #lendários
    ["Mewtwo",100,100,85,100],
    ["Rayquaza",85,100,100,100]
]

import random
random.shuffle(baralho)

print("==================================")
print ("    Bem-vindo ao Super Trunfo de Pokemon!    ")
print ("O objetivo do jogo é vencer o adversário escolhendo a melhor carta com base em  uma das quatro categorias: vida, ataque, defesa ou velocidade.") 
print("===================================")

print()
print("1 - Jogador vs Jogador")
print("2 - Jogador vs Máquina")
print()

modo = int(input("Escolha o modo de jogo: "))

#entregar as cartas para os jogadores
jogador1 = baralho[:len(baralho)//2]
jogador2 = baralho[len(baralho)//2:]
print ("Jogador 1, suas cartas são:")
print()
for carta in jogador1:  
    print (carta[0])
print()
print ("Jogador 2, suas cartas são:")
print()
for carta in jogador2:  
    print (carta[0])        

print()
#mostrar a primeira carta de cada jogador
def mostrar_carta(): 
    print("Carta do Jogador 1:")
    print("Pokemon:", jogador1[0][0])
    print("Vida:", jogador1[0][1])
    print("Ataque:", jogador1[0][2])
    print("Defesa:", jogador1[0][3])
    print("Velocidade:", jogador1[0][4])

    print()
    print("Carta do Jogador 2:")
    print("Pokemon:", jogador2[0][0])
    print("Vida:", jogador2[0][1])
    print("Ataque:", jogador2[0][2])
    print("Defesa:", jogador2[0][3])
    print("Velocidade:", jogador2[0][4])
    print()

    print()
    print("1 - Vida")
    print("2 - Ataque")
    print("3 - Defesa")
    print("4 - Velocidade")
    print()
#função para jogar uma rodada
def rodada():
    if modo == 1:
        print("Jogador 1, é sua vez de escolher um atributo.")
        atributo = int(input("Jogador 1, Escolha um atributo: "))
    else:
        atributo = int(input( "Escolha um atributo para competir: "))    
       

    carta1 = jogador1.pop(0)
    carta2 = jogador2.pop(0)

    if carta1[atributo] > carta2[atributo]:
        print("===============================")    
        print(        "Jogador 1 venceu!      ")
        print("===============================")
        jogador1.append(carta1)
        jogador1.append(carta2)

        print("jogador 1 recebeu as cartas:", carta1[0], "e", carta2[0])
        print("Jogador 1 agora tem", len(jogador1), "cartas.")
        print("Jogador 2 agora tem", len(jogador2), "cartas.")     

    elif carta1[atributo] < carta2[atributo]:
        print("===============================")
        print("       Jogador 2 venceu!       ")
        print("===============================")
        jogador2.append(carta1)
        jogador2.append(carta2)
        print("jogador 2 recebeu as cartas:", carta1[0], "e", carta2[0])
        print("Jogador 2 agora tem", len(jogador2), "cartas.")
        print("Jogador 1 agora tem", len(jogador1), "cartas.")

    else:
        print("===============================")
        print("            Empate!            ")
        print("===============================")
        print("As cartas retornam para os jogadores.")
        jogador1.append(carta1)
        jogador2.append(carta2)

#Chama a primeira rodada do jogo
print("================================")
print("      Vamos começar o jogo!     ")
print("================================")   
mostrar_carta()
rodada()

while len(jogador1) > 0 and len(jogador2) > 0:

    print("================================")
    print("         Próxima rodada!        ")
    print("================================")
    print()
    mostrar_carta()
    rodada()

#verificar o mestre Pokemon!!!  
if len(jogador1) > 0:
    print("==============================================")
    print("                   PARABÉNS!                  ")
    print("     Jogador 1 se tornou o mestre Pokemon!    ")
    print("==============================================")

else:
    print("==============================================")
    print("                   PARABÉNS!                  ")
    print("     Jogador 2 se tornou o mestre Pokemon!    ")
    print("==============================================")