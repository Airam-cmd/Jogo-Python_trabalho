import random
import time

print("O ULTIMO SOBREVIVENTE")


nome = input("Digite o nome do jogador: ")
vida = 100
pocoes = 3


inimigos = [
    {"nome": "Goblin", "vida": 40, "ataque": 10},
    {"nome": "Orc", "vida": 65, "ataque": 15},
    {"nome": "Dragao", "vida": 100, "ataque": 20}
]


def mostrar_status():
    print("\n--- STATUS ---")
    print(f"Jogador: {nome}")
    print(f"Vida: {vida}/100")
    print(f"Pocoes: {pocoes}")



print(f"\nBem-vindo, {nome}!")
print("Voce precisa derrotar tres inimigos para escapar.\n")
time.sleep(1)


for inimigo in inimigos:

    if vida <= 0:
        break

    
    print(f"UM {inimigo['nome']} APARECEU!")

    
    while vida > 0 and inimigo["vida"] > 0:

        mostrar_status()

        print(f"\nInimigo: {inimigo['nome']}")
        print(f"Vida do inimigo: {inimigo['vida']}")

        print("\nO que deseja fazer?")
        print("[1] Atacar")
        print("[2] Defender")
        print("[3] Usar pocao")

        try:
            escolha = input("Escolha: ")
        except ValueError:
            print("\nDigite um numero entre 1 e 3!")
            continue

        defendendo = False

        if escolha == "1":

            dano = random.randint(10, 20)
            inimigo["vida"] -= dano

            print(f"\nVoce causou {dano} de dano!")

        elif escolha == "2":

            defendendo = True
            print("\nVoce se preparou para defender!")

        elif escolha == "3":

            if pocoes > 0:

                if vida < 100:
                    vida += 30

                    if vida > 100:
                        vida = 100

                    pocoes -= 1
                    print("\nVoce recuperou 30 pontos de vida!")

                else:
                    print("\nSua vida ja esta cheia!")
                    continue

            else:
                print("\nVoce nao possui mais pocoes!")
                continue

        
        if inimigo["vida"] > 0:

            dano_inimigo = random.randint(
                5, inimigo["ataque"]
            )

            if defendendo:
                dano_inimigo //= 2

            vida -= dano_inimigo

            print(f"\nO {inimigo['nome']} causou "
                  f"{dano_inimigo} de dano!")

            if vida < 0:
                vida = 0

        time.sleep(1)

    
    if vida > 0:
        print(f"\nVoce derrotou o {inimigo['nome']}!")
        print("Prepare-se para o proximo inimigo.\n")
        time.sleep(1)

    else:
        print("\nVoce foi derrotado!")
        break



if vida > 0:
    print(f"""PARABENS, {nome}!
    Voce derrotou todos os inimigos!
    Com isso, você conseguiu escapar da masmorra!""")
   
else:
    print("FIM DE JOGO!")
    print("Você morreu e nao conseguiu escapar ;(")