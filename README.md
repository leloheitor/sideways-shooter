# Alien Invasion — Sideways Shooter 🚀

Um *shoot 'em up* lateral feito em **Python + Pygame**. É uma releitura do clássico
"Alien Invasion" (do livro *Python Crash Course*), mas girado 90°: a nave fica na
**esquerda** da tela, a frota alienígena avança da **direita para a esquerda**, e
você atira para a direita usando **três tipos de projétil diferentes**.

![Gameplay do Sideways Shooter](docs/gameplay.gif)

---

## ✨ Destaques

Além da base do tutorial, este projeto adiciona vários sistemas próprios:

- **3 tipos de tiro** com comportamentos distintos (normal, lento e super perfurante).
- **Barreiras móveis** que sobem e descem e bloqueiam alguns projéteis — adicionando
  um elemento tático ao posicionamento.
- **Progressão de dificuldade**: a cada fase os aliens ficam mais rápidos e valem mais
  pontos, e você ganha um tiro especial.
- **Placar (HUD)** com pontuação, recorde, nível, vidas restantes, ícones dos comandos
  de cada tiro e um **contador de super tiros disponíveis**.
- **Áudio**: música de fundo em loop e efeitos sonoros próprios para cada tipo de tiro
  e para a destruição de aliens.

---

## 🎮 Controles

| Tecla            | Ação                                   |
| ---------------- | -------------------------------------- |
| `W`              | Mover a nave para cima                  |
| `S`              | Mover a nave para baixo                 |
| `Espaço`         | Disparar tiro normal                    |
| `Shift Esquerdo` | Disparar tiro lento                     |
| `E`              | Disparar super tiro (quando disponível) |
| `Q`              | Sair do jogo                            |

Clique no botão **"Jogar"** para iniciar uma partida.

---

## 🔫 Tipos de tiro

| Tiro       | Tecla    | Cor     | Máx. na tela        | Contra aliens          | Contra barreiras        |
| ---------- | -------- | ------- | ------------------- | ---------------------- | ----------------------- |
| **Normal** | `Espaço` | Branco  | 3                   | Destrói 1 e some       | Bloqueado               |
| **Lento**  | `Shift`  | Laranja | 2                   | Destrói 1 e some       | **Atravessa** a barreira |
| **Super**  | `E`      | Verde   | Ganho por fase      | **Perfurante** (vários) | Bloqueado               |

> O **super tiro** começa em 0 e você ganha **+3 a cada fase concluída**. Ele é grande,
> rápido e atravessa vários aliens de uma vez — mas é um recurso limitado, então use com
> sabedoria.

---

## 📈 Progressão e pontuação

- Cada alien destruído vale **50 pontos** na primeira fase.
- Ao **limpar toda a frota**, você avança de nível e:
  - os aliens ficam **mais rápidos**;
  - sua nave fica **mais rápida**;
  - os aliens passam a valer **+50% de pontos**;
  - você recebe **+3 super tiros**.
- Você começa com **3 vidas**. Perde uma vida se um alien encostar na nave **ou**
  chegar até a borda esquerda da tela.
- O **recorde** é exibido no topo durante a partida.

---

## 🔊 Áudio

- **Música de fundo** em loop, iniciada ao começar a partida e com *fade-out* no game over.
- **Efeitos sonoros** próprios para cada ação, sintetizados a partir das características de
  cada projétil (mais agudo/curto no normal, grave/pesado no lento, potente no super):

| Evento                  | Som               |
| ----------------------- | ----------------- |
| Disparo do tiro normal  | `bullet.wav`      |
| Disparo do tiro lento   | `slowbullet.wav`  |
| Disparo do super tiro   | `superbullet.wav` |
| Alien destruído         | `alien.wav`       |

---

## 🛠️ Tecnologias

- **Python 3**
- **[Pygame](https://www.pygame.org/)**
- **[pytest](https://docs.pytest.org/)** — testes unitários

---

## ▶️ Como rodar

1. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

2. Rode o jogo a partir da pasta do projeto:

   ```bash
   cd C:\Py\sideways_shooter
   python sideways.py
   ```

> 💡 Os assets são localizados a partir da pasta do próprio script (via `pathlib`),
> então o jogo também funciona se você executá-lo de qualquer outro diretório.

---

## 🧪 Testes

Testes unitários com **pytest** cobrindo a lógica isolável: as configurações derivadas
(`Settings`) e o `GameStats` (reset e persistência do recorde). O pygame roda em modo
*headless* (drivers "dummy"), então os testes não abrem janela nem usam som.

```bash
pip install pytest
python -m pytest
```

---

## 📂 Estrutura

O código é organizado em **um módulo por classe**, e o `sideways.py` é o ponto de
entrada que importa tudo e roda o jogo.

```
sideways_shooter/      # pasta do projeto (autocontida)
│
│   # --- Código (uma classe por arquivo) ---
├── sideways.py        # Ponto de entrada: classe AlienInvasion + loop do jogo
├── settings.py        # Settings — todas as configurações
├── game_stats.py      # GameStats — pontuação, vidas, recorde (load/save)
├── scoreboard.py      # ScoreBoard — placar/HUD
├── button.py          # Button — botão "Jogar"
├── ship.py            # Ship — a nave
├── alien.py           # Alien — o inimigo
├── barrier.py         # Barrier — a barreira móvel
├── bullet.py          # Bullet — tiro normal
├── slow_bullet.py     # SlowBullet — tiro lento
├── super_bullet.py    # SuperBullet — super tiro
│
│   # --- Testes ---
├── conftest.py        # Fixtures + setup do pygame headless
├── pytest.ini         # Configuração do pytest
├── tests/
│   ├── test_settings.py
│   └── test_game_stats.py
│
│   # --- Assets ---
├── ship2.bmp          # Sprite da nave
├── alien2.bmp         # Sprite do alien
├── barreira.bmp       # Sprite da barreira
├── superalien.bmp     # Sprite (reservado para o SuperAlien)
├── bala.bmp           # Ícone do tiro normal no HUD
├── bala2.bmp          # Ícone do tiro lento no HUD
├── bala3.bmp          # Ícone do super tiro no HUD
├── musica.wav         # Música de fundo (loop)
├── bullet.wav         # Som do tiro normal
├── slowbullet.wav     # Som do tiro lento
├── superbullet.wav    # Som do super tiro
├── alien.wav          # Som de alien atingido/destruído
├── high_score.json    # Recorde salvo (gerado em runtime, fora do git)
│
│   # --- Projeto ---
├── requirements.txt   # Dependências (pygame-ce)
├── .gitignore
└── README.md
```


## 🙏 Créditos

Projeto baseado no jogo "Alien Invasion" do livro *Python Crash Course* (Eric Matthes),
adaptado e estendido para um formato de tiro lateral com mecânicas próprias.
