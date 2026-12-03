vida_inimigo = 10
dano_carta = 3
vida_jogador = 8


print('Você encontrou um Goblin com 10 de vida!')
while vida_inimigo > 0 and vida_jogador > 0:
    escolha = input('[1] Jogar Golpe | [0] Sair: ').strip()
    if escolha == '0':
        break
    if escolha != '1':
        print('Escolha 1 ou 0.')
        continue

    vida_inimigo = max(0, vida_inimigo - dano_carta)
    print(f'Golpe causou {dano_carta} de dano. Vida do Goblin: {vida_inimigo}')
    if vida_inimigo > 0:
        vida_jogador = max(0, vida_jogador - 2)
        print(f'O Goblin revidou! Sua vida: {vida_jogador}')

if vida_inimigo == 0:
    print('Você venceu!')
elif vida_jogador == 0:
    print('Você perdeu!')