vida_inimigo = 10
dano_carta = 3
vida_jogador = 8
turno = 1



print('Você encontrou um Goblin com 10 de vida!')
while vida_inimigo > 0 and vida_jogador > 0:
    if turno % 3 == 0:
        dano_goblin = 5
        print('O Goblin vai usar um ataque forte neste turno!')
    else:
        dano_goblin = 2
    escolha = input('[1] Golpe | [2] Guarda | [0] Sair: ').strip()
    bloqueio = 0

    if escolha == '0':
        break
    elif escolha == '1':
        vida_inimigo = max(0, vida_inimigo - dano_carta)
        print(f'Golpe! Vida do Goblin: {vida_inimigo}')
    elif escolha == '2':
        bloqueio = 4
        print('Você usou Guarda!')
    else:
        print('Escolha 1, 2 ou 0.')
        continue

    if vida_inimigo > 0:
        dano_recebido = max(0, dano_goblin - bloqueio)
        vida_jogador = max(0, vida_jogador - dano_recebido)
        print(f'O Goblin causou {dano_recebido} de dano. Sua vida: {vida_jogador}')
        turno += 1
if vida_inimigo == 0:
    print('Você venceu!')
elif vida_jogador == 0:
    print('Você perdeu!')