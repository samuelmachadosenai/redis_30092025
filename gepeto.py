from random import randint
import time
import os
import redis

# === CONFIGURAÇÃO DO REDIS ===
# coloque o IP do servidor Redis (pode ser o mesmo da tua rede)
r = redis.Redis(host='10.1.68.172', port=6379, db=0)

# === FUNÇÕES DO JOGO ===

def front(state: int, user_credits, user_j=0, machine_j=0, msg=""):
    choi = ["👊", "🖐", "✌", "??"]
    if user_j > 0:
        user_j = choi[user_j - 1]
    else:
        user_j = " "
    if machine_j > 0:
        machine_j = choi[machine_j - 1]
    else:
        machine_j = " "

    os.system("cls" if os.name == "nt" else "clear")
    print("+-------------------------------+")
    print(f"+user_credits:{user_credits}\t\t\t+")
    print("+-------------------------------+")
    print("+        ._._.     _|.|_        +")
    if state == 0:
        print("+       (´-_-`)   [´-_-`]       +")
        print("+       \\\\  //     \\\\  //       +")
        print(f"+       [{user_j}]//|     |\\\\[{machine_j}]     +")
    elif state == 1:
        print("+       (´-_-`)   [´-_-`]       +")
        print("+        | \\\\ \\\\  // // |       +")
        print(f"+        +--\\[{user_j}][{machine_j}]/--+       +")
    elif state == 2:
        print("+       (*`_´*) 🖕[ ´-_-]       +")
        print("+     \\\\//   \\\\//  | \\_/|       +")
        print("+        +--+      |+--+|       +")
    elif state == 3:
        print("+       (-_-` )🖕 [*`_´*]       +")
        print("+       |\\_/ |  \\\\//   \\\\//     +")
        print("+        +--+      |+--+|       +")
    print("+       / || \\     / || \\       +")
    print("+_______c_|_|_'___c_|_|_'_______+")
    if msg:
        print(f"\n{msg}\n")


def ui(typee: int = 1, user_credits=0):
    if typee == 1:
        while True:
            try:
                select = int(input("1) 👊\n2) 🖐\n3) ✌\nDigite sua jogada: "))
                if select > 0 and select < 4:
                    return user_credits, select
            except:
                pass
    elif typee == 2:
        print("+------------------+\n|######  #  #######|\n|# @ #   #  # # @ #|\n|#####  ##  # #####|")
        print("|# ##  # #  # #  ##|\n|##    #   #  ##  #|\n|#   # #    #   #  |\n|##### #   #   #  #|")
        print("|# @ #   #  #    ##|\n|#####  #   ##    #|\n+------------------+\nRealize o pagamento com o QR code!")
        os.system("pause" if os.name == "nt" else "read -p 'Pressione enter...'")
        return user_credits + 1, None


def anime(user_credits, user_j, machine_j):
    front(state=0, user_credits=user_credits)
    for ii in range(1, 4):
        front(state=0, user_credits=user_credits, user_j=user_j, machine_j=ii)
        time.sleep(0.5)
    for ii in range(1, 4):
        front(state=0, user_credits=user_credits, user_j=user_j, machine_j=ii)
        time.sleep(0.5)
    front(state=1, user_credits=user_credits, user_j=user_j, machine_j=machine_j)
    time.sleep(2)
    if user_j == machine_j:
        return 0
    elif (user_j == 1 and machine_j == 2) or (user_j == 2 and machine_j == 3) or (user_j == 3 and machine_j == 1):
        front(state=3, user_credits=user_credits)
        time.sleep(2)
        return -1
    else:
        front(state=2, user_credits=user_credits)
        time.sleep(2)
        return 1


def generete_win(choi=1):
    return 1 if choi == 3 else choi + 1


def generete_lost(choi=1):
    return 3 if choi == 1 else choi - 1


# === MULTIPLAYER COM REDIS ===
def esperar_adversario(partida, player):
    while True:
        dados = r.hgetall(partida)
        p1 = dados.get(b"p1", b"").decode()
        p2 = dados.get(b"p2", b"").decode()
        if p1 != "" and p2 != "":
            return (int(p1), int(p2))
        front(state=0, user_credits=0, msg="Esperando o outro jogador...")
        time.sleep(0.5)


# === LOOP PRINCIPAL ===
if __name__ == '__main__':
    user_credits = 0
    cw = 0
    cl = 0
    partida = "jokenpo001"

    print("=== JOKENPÔ MULTIPLAYER ===")
    player = input("Você é o jogador 1 ou 2? (1/2): ").strip()

    while True:
        front(state=0, user_credits=user_credits)

        if user_credits > 0:
            user_credits, user_j = ui(1, user_credits)

            # Envia jogada para o Redis
            r.hset(partida, f"p{player}", user_j)

            # Espera o outro jogador
            p1, p2 = esperar_adversario(partida, player)

            # Define a jogada do oponente
            if player == "1":
                machi_j = p2
            else:
                machi_j = p1

            # Calcula e mostra resultado
            resul = anime(user_credits=user_credits, user_j=user_j, machine_j=machi_j)

            if resul < 0:
                cw += 1
            else:
                cl += 1

            user_credits += resul

            # Limpa o round para próxima rodada
            r.hset(partida, mapping={"p1": "", "p2": ""})

        else:
            user_credits, select = ui(2, user_credits)