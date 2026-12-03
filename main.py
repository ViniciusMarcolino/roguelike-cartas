import random
import sqlite3


vida_inimigo = 10
dano_carta = 3
vida_jogador = 8
turno = 1
baralho = ['Golpe', 'Golpe', 'Guarda', 'Guarda']
pilha = baralho.copy()
random.shuffle(pilha)
descarte = []
mao = [pilha.pop(), pilha.pop()]


print('Você encontrou um Goblin com 10 de vida!')
while vida_inimigo > 0 and vida_jogador > 0:
    if turno % 3 == 0:
        dano_goblin = 5
        print('O Goblin vai usar um ataque forte neste turno!')
    else:
        dano_goblin = 2
    escolha = input(f'[1] {mao[0]} | [2] {mao[1]} | [0] Sair: ').strip()
    bloqueio = 0

    if escolha == '0':
        break
    if escolha not in ('1', '2'):
        print('Escolha 1, 2 ou 0.')
        continue

    carta = mao[int(escolha) - 1]

    if carta == 'Golpe':
        vida_inimigo = max(0, vida_inimigo - dano_carta)
        print(f'Golpe! Vida do Goblin: {vida_inimigo}')
    else:
        bloqueio = 4
        print('Você usou Guarda!')

    if vida_inimigo > 0:
        dano_recebido = max(0, dano_goblin - bloqueio)
        vida_jogador = max(0, vida_jogador - dano_recebido)
        print(f'O Goblin causou {dano_recebido} de dano. Sua vida: {vida_jogador}')
        turno += 1
        if vida_jogador > 0 and vida_inimigo > 0:
         descarte.extend(mao)
        if not pilha:
            pilha = descarte
            descarte = []
            random.shuffle(pilha)
            print('Pilha vazia! O descarte foi embaralhado.')
        mao = [pilha.pop(), pilha.pop()]
resultado = None

if vida_inimigo == 0:
    resultado = 'vitoria'
    print('Você venceu!')
elif vida_jogador == 0:
    resultado = 'derrota'
    print('Você perdeu!')

if resultado is not None:
    banco = sqlite3.connect('partidas.db')
    banco.execute('''
        CREATE TABLE IF NOT EXISTS partidas (
            id INTEGER PRIMARY KEY,
            resultado TEXT NOT NULL,
            turnos INTEGER NOT NULL,
            vida_final INTEGER NOT NULL
        )
    ''')
    banco.execute(
        'INSERT INTO partidas (resultado, turnos, vida_final) VALUES (?, ?, ?)',
        (resultado, turno - 1, vida_jogador)
    )
    banco.commit()
    banco.close()
    print('Partida salva no histórico!')