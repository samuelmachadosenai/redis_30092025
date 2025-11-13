from random import randint
import time
import os
import redis

# Conexão Redis
r = redis.Redis(host='127.0.0.1', port=6379, db=0)


def front(state: int, user_credits, user_j=0, machine_j=0):
    choi = ["👊", "🖐", "✌"]

    uj = choi[user_j - 1] if user_j in [1, 2, 3] else " "
    mj = choi[machine_j - 1] if machine_j in [1, 2, 3] else " "

    os.system("cls" if os.name == "nt" else "clear")
    print("+-------------------------------+")
    print(f"+ user_credits:{user_credits}\t\t+")
    print("+-------------------------------+")
    print("+        ._._.     _|.|_        +")

    if state == 0:
        print("+       (´-_-`)   [´-_-`]       +")
        print("+       \\\\  //     \\\\  //       +")
        print(f"+       [{uj}]//|     |\\\\[{mj}]     +")

    elif state == 1:
        print("+       (´-_-`)   [´-_-`]       +")
        print("+        | \\\\ \\\\  // // |       +")
        print(f"+        +--\\[{uj}][{mj}]/--+       +")

    elif state == 2:
        print("+       (*`_´*) 🖕[ ´-_-]        +")
        print("+     \\\\//   \\\\//  | \\_/|        +")
        print("+        +--+      |+--+|        +")

    elif state == 3:
        print("+       (-_-` )🖕 [*`_´*]        +")
        print("+       |\\_/ |  \\\\//   \\\\//      +")
        print("+        +--+      |+--+|        +")

    print("+       / || \\     / || \\       +")
    print("+_______c_|_|_'___c_|_|_'_______+")


def ui(typee: int = 1, user_credits=0):
    if typee == 1:
        while True:
            try:
                select = int(input("1) 👊\n2) 🖐\n3) ✌\nDigite sua jogada: "))
                if 1 <= select <= 3:
                    return user_credits, select
            except:
                pass

    elif typee == 2:
        print("+------------------+\n|######  #  #######|\n|# @ #   #  # # @ #|\n|#####  ##  # #####|")
        print("|# ##  # #  # #  ##|\n|##    #   #  ##  #|\n|#   # #    #   #  |\n|##### #   #   #  #|")
        print("|# @ #   #  #    ##|\n|#####  #   ##    #|\n+------------------+\nRealize o pagamento com o QR code!")
        os.system("pause")
        return user_credits + 1, None


def anime(user_credits, user_j, machine_j):
    front(0, user_credits)
    for ii in range(1, 4):
        front(0, user_credits, user_j, ii)
        time.sleep(0.4)

    front(1, user_credits, user_j, machine_j)
    time.sleep(1.5)

    # Empate
    if user_j == machine_j:
        return 0

    # Usuário perde
    if (user_j == 1 and machine_j == 2) or \
       (user_j == 2 and machine_j == 3) or \
       (user_j == 3 and machine_j == 1):
        front(3, user_credits, user_j, machine_j)
        time.sleep(1.5)
        return -1

    # Usuário ganha
    front(2, user_credits, user_j, machine_j)
    time.sleep(1.5)
    return 1


def reset_sala(sala):
    r.hset(f"sala:{sala}", "p1", "")
    r.hset(f"sala:{sala}", "p2", "")


if __name__ == '__main__':
    user_credits = 0

    sala = input("Nome da sala: ")
    jogador = input("Você é o jogador 1 ou 2? ")

    # Criar sala (redis antigo)
    if jogador == "1":
        reset_sala(sala)

    while True:

        front(0, user_credits)

        user_credits, user_j = ui(1, user_credits)

        # Enviar jogada
        r.hset(f"sala:{sala}", f"p{jogador}", user_j)

        print("Esperando o outro jogador...")

        # Esperar outro jogador
        while True:
            dados = r.hgetall(f"sala:{sala}")

            # como Redis 2.6 devolve bytes, testamos assim:
            if b"p1" in dados and b"p2" in dados:
                if dados[b"p1"] not in [b"", None] and \
                   dados[b"p2"] not in [b"", None]:
                    break

            time.sleep(0.3)

        # Jogadas
        p1 = int(dados[b"p1"])
        p2 = int(dados[b"p2"])

        # Animação + resultado
        if jogador == "1":
            resul = anime(user_credits, p1, p2)
        else:
            resul = anime(user_credits, p2, p1)

        user_credits += resul

        # Reset sala
        reset_sala(sala)

        print("\nNova rodada começando...\n")
        time.sleep(1.2)