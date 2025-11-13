from random import randint
import time
import os
import redis

# Conexão Redis
r = redis.Redis(host='127.0.0.1', port=6379, db=0)


def front(state: int, user_credits, user_j=0, machine_j=0):
    choi = ["👊", "🖐", "✌"]

    # Evita erro caso ainda não tenha jogada
    uj = choi[user_j - 1] if user_j in [1,2,3] else " "
    mj = choi[machine_j - 1] if machine_j in [1,2,3] else " "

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

    elif state == 2:   # VITÓRIA DO USUÁRIO
        print("+       (*`_´*) 🖕[ ´-_-]        +")
        print("+     \\\\//   \\\\//  | \\_/|        +")
        print("+        +--+      |+--+|        +")

    elif state == 3:   # DERROTA DO USUÁRIO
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

    # ANIMAÇÃO PRE-JOGO
    front(0, user_credits)
    for ii in range(1, 4):
        front(0, user_credits, user_j, ii)
        time.sleep(0.4)

    front(1, user_credits, user_j, machine_j)
    time.sleep(1.5)

    # Lógica do resultado (usando números)
    if user_j == machine_j:
        return 0

    # user perde
    if (user_j == 1 and machine_j == 2) or \
       (user_j == 2 and machine_j == 3) or \
       (user_j == 3 and machine_j == 1):
        front(3, user_credits, user_j, machine_j)
        time.sleep(1.5)
        return -1

    # user ganha
    front(2, user_credits, user_j, machine_j)
    time.sleep(1.5)
    return 1


if __name__ == '__main__':
    user_credits = 0

    sala = input("Nome da sala: ")
    jogador = input("Você é o jogador 1 ou 2? ")

    # Cria sala no Redis caso seja o jogador 1
    if jogador == "1":
        r.hset(f"sala:{sala}", mapping={"p1": "", "p2": ""})

    while True:
        # Tela inicial
        front(0, user_credits)

        # Escolha jogada
        user_credits, user_j = ui(1, user_credits)

        # Envia jogada pro Redis
        r.hset(f"sala:{sala}", f"p{jogador}", user_j)
        print("Esperando o outro jogador...")

        # Espera jogada do outro
        while True:
            dados = r.hgetall(f"sala:{sala}")
            if dados.get(b"p1") not in [b"", None] and \
               dados.get(b"p2") not in [b"", None]:
                break
            time.sleep(0.3)

        # Jogadas
        p1 = int(dados[b"p1"].decode())
        p2 = int(dados[b"p2"].decode())

        # Mostra animação correta
        if jogador == "1":
            resul = anime(user_credits, p1, p2)
        else:
            resul = anime(user_credits, p2, p1)

        # Atualiza créditos
        user_credits += resul

        # Reseta sala
        r.hset(f"sala:{sala}", mapping={"p1": "", "p2": ""})

        print("\nNova rodada começando...\n")
        time.sleep(1.5)