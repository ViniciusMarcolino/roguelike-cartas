# Heirs of Olympus — Herdeiros do Olimpo

**Projeto pessoal em desenvolvimento | Python · SQLite · Git**

Heirs of Olympus é a evolução de um protótipo de roguelike de cartas por turnos. Inspirado na mitologia grega e romana, o jogo propõe heróis de linhagens divinas, monstros mitológicos e combinações entre cartas de diferentes divindades em uma jornada para impedir o retorno de Cronos.

> **Estado desta versão pública:** protótipo de combate no terminal. A temática, o catálogo de cartas e a arquitetura da versão Heirs of Olympus estão em planejamento/desenvolvimento; as funcionalidades descritas como futuras ainda não fazem parte desta versão jogável.

## O que já está implementado neste repositório

- Combate por turnos entre o jogador e um Goblin.
- Cartas **Golpe** (dano) e **Guarda** (bloqueio).
- Baralho embaralhado, mão, pilha de compra e descarte.
- Ataque forte do inimigo anunciado a cada terceiro turno.
- Validação da entrada do jogador.
- Gravação de vitórias e derrotas, turnos e vida final em um banco SQLite local.

## Executar o protótipo

Requisitos: Python 3. Não há dependências externas para o protótipo.

```powershell
git clone https://github.com/ViniciusMarcolino/roguelike-cartas.git
cd roguelike-cartas
py main.py
```

No Linux ou macOS, utilize `python3 main.py`.

Escolha **1** ou **2** para usar a carta na posição correspondente da mão, ou **0** para sair. Ao terminar uma partida, o programa grava o resultado em `partidas.db`.

## Dados e SQL

O histórico usa a tabela `partidas`, com os campos `id`, `resultado`, `turnos` e `vida_final`. Após concluir uma partida, é possível consultar o total por resultado:

```sql
SELECT resultado, COUNT(*) AS quantidade
FROM partidas
GROUP BY resultado
ORDER BY resultado;
```

A contagem de turnos ainda precisa de validação antes de ser usada como métrica de balanceamento. O banco local não é necessário para executar o jogo a partir de um clone limpo.

## Próximas etapas — visão de Heirs of Olympus

- Separar as regras de combate da interface e acrescentar testes automatizados.
- Evoluir o baralho com energia, estados e cartas definidas em dados.
- Desenvolver uma primeira linhagem inspirada em Poseidon, com combos de água e sinergias com outras divindades.
- Adicionar inimigos, recompensas e progressão de partidas.
- Criar uma interface gráfica com arte original e analisar métricas das partidas com SQL e Python.

O objetivo é usar o jogo como projeto de aprendizado e portfólio em desenvolvimento de software, persistência de dados e análise de métricas, com evolução incremental e decisões documentadas.

**Autor:** [Vinicius Marcolino](https://github.com/ViniciusMarcolino).
