"""Jogo de plataforma em Pygame.
Setas ou A/D: andar | Espaço, W ou seta para cima: pular | Shift: correr | R: reiniciar | M: menu | Esc: sair
Controle: analógico ou direcional anda | A (ou X) pula e confirma | X (ou quadrado) corre | Start: menu
"""
import base64
import io
import json
import os
import math
import random
import sys
import pygame

LARGURA, ALTURA, T = 854, 480, 40
GRAVIDADE, PULO, VELOCIDADE = 0.7, -14.5, 4
CORRIDA = 7

# desenho do personagem (6 quadros: 2 andando, subindo, caindo, 4 correndo)
SPRITE = "iVBORw0KGgoAAAANSUhEUgAAAMYAAAAdCAYAAADxYhOxAAAHd0lEQVR4nO1cv2scRxT+zrhOcVFzd+LSHEYnjKVCl8KFEyyjQhIJCFcphBEOCPwXmCQmGOJASoPhwMGEFK6MIY6lQljCNiEEy8XFBMuIw8VGd9eIA6dM4U1x92bfzs7Mzt7OyFakDwQ7szPffPv2za83eyrgHaBUrIYA0OsHBZ7mecfIh8Nm4/dN70nTTddiqf7tyzMAgC9/RCzN8/Lwuzauz5d21G3sW++oUDaUFPscPM3zbMWWitWQ6k9MVgEAr14GyjTxZ+F2rdcnry/uw2Zjn3rzItGID7HEOTFZjdWVId/Pwu1Sr09eX9yHzcY+9bpArAEfYrlRCa3dLqZPlbV8HDbcro17EE52lG3sU68rnKALLpYEtXa7scKq0QEYTKd8rakC1QUQM4CKT25XBV96fdrh2MZ+9brECTnDl9hXL4NY+dZuFwtnZ2JpuV2bkcGXXp8v7djGfvW6QKJj+BBLdaZPlQXfV5c+AwAsnJ0RabpeODtjbWBfxvX50o5t7FcvoVSshnzWonTaTAawPUapWA2vnCuLB2vtdoVQE7776QFuPe2mrtmvnBvwLk1OoP7xqcGNz6+i/OFH6N5ZTaTLK00rTtd6D8IOR93GvvRybiBfBE2cY/T6QeHWU4RXhumlyYmolEFsmgE4d/fOKnae7aY9lxV86T0IOxx1G/vSC6gjaLcvI5Z+9TKInZuotMaWUgOxdqOCE/zyfWRYKd29s5q6efOl16cdjm2cghx6eQQNGHQAvgeiNN8z6YIEynMM6sViektBliluc/V8gre80hTXZISdZ7uYbW4peeUHGUUvh+oU1yWvjMNg48Om13UIOPFJSK8fFMorzXBz9Xyisk6sLXr9oDDb3Ao3h2kyBh8hiM9kAF6+vNJEeaWJrHoljlCR54RX9Qzvu40Ps17u/DYRNLkMwbg5IkOoRomsxiXO7coYAKCytq8s01kY3G909o0dQx49suqVeYBohnDJm7YBdWFjeabLa2PfemXOLHo5eBt8xuAOTwGDtd+fJ+4RVBE07VTv2ric04bXxF0qVsP6/AYAYGd9DkA2ZwAAXp93Ah+8XDdPu7Axad68eB9ANILruPN0ChcOnJVbZV/+rPzduYygJZZSsgOnYbsyhgbUO3vOWZ/fwPIwvXljDuVpoNuKylD67dXXuLT+BwCgPgVgfS7B3esHBazPhfX5DeGI+PMLK72iPJLO64sXUDtwo7OP7coYOgtjzhyYoHNekT890GTL3esHhQYQ2ugFEg6sbYcGCxu9afpcRtBiUSnhwFN3sTx1F5W1fZQlQZR+e/W1KFef3zB+YsGdpvvXwwSX3AYvo+Pu9YMCjeoArPUSVM7rk1eHytq+0il4vikSQ3pn7y1h9t5SrIPKmuU803uTwR04Te+osNELRPs/1YDpKoImZow0B+621A5cPr0YiVaM7nL5N8HNKN1Sc1MZ4taBRniRccOslzt82lmGa17inMXAxvX5JVFPnj3lPBvb6sB5VI43Cqz0IlrWmZaU9fmNmP1s9Mp1UpESAlbNaMofKrly4CiCNJxS15uJMrKBOffOt/8OEhfV4gF1qFWnl5dPgy9eHfI4cKIjM3CtKt3U6QQPgw8HlgfgLHp31ucEp2kAchFBO0lifTowj9CQsWW+bgv4+7d/Evy2sXZbvXmRh9eXA8t5ifOYFM3kJPzd+XRgOVCg4laB7Gdzqp43BBybMVw7MPVe8VBDNBZrpucC0NbWTYOt3qxwxevagY3lFXw8T4zmF1eTBeHfgamsztdUeZkioL++GO57thJlPvjGHGA6SY35cmBVXq12Bu32C23aVNcEG72jwBcvIa8Dq2D77oDogDNt3+XCgfP4mg1cRVVjHxHKlXw5MOfo7MUfuLPXzsyn06fT+y555RCpawceBabTefm+Cwd2rR+IL/2WMdgn7zy4qVzu0bHA3A9fo3x6EfUpoA6EfOmn3HyXitWwMl4TL5+ct7PXRmU8zTBmDBsOo2VBG9vXLwyv7b6vUemNNlNVcZKdV69rO9DJ8WxzyypEKiNj4CD140AbLora2JQdFXn1JvbI0tKPZjNV8OhNcDPae7A9svbf5xicNebUecAjAqN+ekzO27j2CIByxmGfaLStD7V4Z9OEHTPZgXQuPwxEp/p5MerEOujCiTaojNdEZ6bfMww7prXexrVHQu/29Qva/QaBOv6oejk6e22h2wTV7FYqVsPGYg2VcaDBgqbxtH4rkPgFH4fJWeme7QGRjMa1R8JJ+PUofLXaGfGX1lbWNug5VYdJ9MI2V88nfi1mCwor9vpBQW5D/tw6Kz/NbNzBR4nwqTSp9NKz5LGHDNtVhEqP7A86/1DVVX6HxHuuPALL91Vl0lAqVsNPPl3S3n/y+H5mPrpWxeLlttL402ygK2cqK+vkMJXPY2sX9Q9aL0/TjJfVF1z4r3IppehZsalRvi9voNPQ6weFJ4/vGz9zyMqXpS0bfv6MpufLYgsfm04TVGv3LBrehV7eOUYNxLjwX6uRzXQiqrr/f4BpFtKVSyubV4cPftd4H/S68N//AKDxp07ZObSDAAAAAElFTkSuQmCC"

# x, y e tamanhos são em blocos de 40 px. O chão fica na linha 10.
FASES = [
    {"largura": 60, "buracos": [(18, 3), (38, 3)],
     "plataformas": [(6, 7, 4), (11, 5, 4), (27, 7, 4), (48, 7, 3), (52, 5, 3)],
     "espinhos": [33, 34], "inimigos": [14, 24, 45]},
    {"largura": 75, "buracos": [(12, 3), (25, 4), (46, 3), (60, 4)],
     "plataformas": [(5, 7, 3), (17, 7, 3), (32, 7, 4), (37, 5, 4), (52, 7, 3), (67, 7, 3)],
     "espinhos": [21, 42, 43, 55], "inimigos": [9, 34, 50, 70]},
]


CORPO = [
    "....kkk.........",
    "...kOOOk........",
    "..kOk.kyk.......",
    "..kOk..k........",
    "..kOk...........",
    "..kOOk......kk..",
    "...kOOk....kOOk.",
    "....kOOkkkkkOk..",
    "...kOOOOOOOOk.kk",
    "..kOrOrOrOOOOkOk",
    "..kOOOOOOOOwOOOk",
    "...krrrrrrrrrkk.",
]
PATAS = [["..kk.kk.kk.kk...", ".kk..kk..kk..kk."], ["...kk.kk.kk.kk..", "...k..k...k..k.."]]
CORES = {"k": (45, 20, 25), "O": (232, 126, 40), "r": (170, 70, 35), "y": (255, 225, 80), "w": (255, 255, 255)}


def criar_escorpiao(patas):
    img = pygame.Surface((16, 14), pygame.SRCALPHA)
    for y, linha in enumerate(CORPO + patas):
        for x, c in enumerate(linha):
            if c in CORES:
                img.set_at((x, y), CORES[c])
    return pygame.transform.scale(img, (48, 42))


def criar_bloco(grama):
    sorte = random.Random(7)
    img = pygame.Surface((20, 20))
    img.fill((150, 96, 56))
    for _ in range(30):
        cor = sorte.choice([(122, 76, 46), (172, 116, 70), (100, 62, 40)])
        img.fill(cor, (sorte.randrange(19), sorte.randrange(19), 2, 1))
    for x, y in ((3, 11), (13, 15)):
        img.fill((186, 170, 150), (x, y, 3, 2))
        img.fill((130, 116, 104), (x, y + 2, 3, 1))
    if grama:
        img.fill((86, 190, 70), (0, 0, 20, 5))
        img.fill((160, 232, 100), (0, 0, 20, 2))
        for x in range(20):
            fundo = 5 + (0, 1, 2, 1, 0)[x % 5]
            img.fill((86, 190, 70), (x, 5, 1, fundo - 5))
            img.set_at((x, fundo), (48, 128, 56))
    return pygame.transform.scale(img, (T, T))


ESPAGUETE = [
    "......rr........",
    ".....rMMr.......",
    "....yrMMrryy....",
    "..yyYyrrrryyYy..",
    ".yYyyyYrryyYyyy.",
    ".yyYyyyYyYyyyYy.",
    "wwwwwwwwwwwwwwww",
    ".wwwwwwwwwwwwww.",
    "..gggggggggggg..",
]


def criar_espaguete():
    cores = {"r": (214, 50, 36), "M": (126, 70, 40), "y": (255, 214, 84), "Y": (222, 160, 40),
             "w": (255, 255, 255), "g": (176, 184, 200)}
    img = pygame.Surface((16, 9), pygame.SRCALPHA)
    for y, linha in enumerate(ESPAGUETE):
        for x, c in enumerate(linha):
            if c in cores:
                img.set_at((x, y), cores[c])
    return pygame.transform.scale(img, (48, 27))


def criar_ceu():
    ceu = pygame.Surface((LARGURA, ALTURA))
    faixas = 24
    for i in range(faixas):
        p = i / (faixas - 1)
        cor = (int(70 + 120 * p), int(150 + 85 * p), int(230 + 20 * p))
        ceu.fill(cor, (0, i * ALTURA // faixas, LARGURA, ALTURA // faixas + 1))
    return ceu


def criar_nuvem():
    img = pygame.Surface((32, 14), pygame.SRCALPHA)
    for cor, desce in (((200, 222, 246), 1), ((255, 255, 255), 0)):
        for x, y, r in ((7, 8, 4), (14, 6, 5), (21, 7, 5), (26, 9, 3)):
            pygame.draw.circle(img, cor, (x, y + desce), r)
        pygame.draw.rect(img, cor, (4, 9 + desce, 25, 3))
    return pygame.transform.scale(img, (160, 70))


MOEDA = [
    "...kkkk...",
    ".kkyyyykk.",
    ".kywwyyok.",
    "kywyooyyok",
    "kywyoyyyok",
    "kyyyoyyyok",
    "kyyyooyyok",
    ".kyyyyyok.",
    ".kkooookk.",
    "...kkkk...",
]


def criar_moedas():
    cores = {"k": (110, 66, 10), "y": (255, 208, 40), "o": (214, 140, 16), "w": (255, 250, 200)}
    base = pygame.Surface((10, 10), pygame.SRCALPHA)
    for y, linha in enumerate(MOEDA):
        for x, c in enumerate(linha):
            if c in cores:
                base.set_at((x, y), cores[c])
    base = pygame.transform.scale(base, (20, 20))
    # larguras diferentes dão a impressão de que a moeda está girando
    return [pygame.transform.scale(base, (largura, 20)) for largura in (20, 16, 10, 4, 10, 16)]


ESPINHO = [
    "....kk....",
    "....kk....",
    "...kwlk...",
    "...kwlk...",
    "...kwlk...",
    "..kwllgk..",
    "..kwllgk..",
    "..kwllgk..",
    ".kwlllggk.",
    ".kwlllggk.",
    "kwllllgggk",
    "kkkkkkkkkk",
    "kddddddddk",
    "kkkkkkkkkk",
]


def criar_espinhos():
    cores = {"k": (38, 34, 58), "w": (232, 240, 255), "l": (170, 184, 214),
             "g": (110, 120, 158), "d": (80, 74, 104)}
    quadros = []
    # cada quadro tem o reflexo em uma posição; os últimos ficam sem brilho (pausa)
    for brilho in range(-2, 42):
        img = pygame.Surface((20, 14), pygame.SRCALPHA)
        for y, linha in enumerate(ESPINHO):
            for x, c in enumerate(linha * 2):
                if c not in cores:
                    continue
                cor = cores[c]
                if c in "wlg" and 0 <= x + y // 2 - brilho < 3:
                    cor = (255, 255, 255)
                img.set_at((x, y), cor)
        quadros.append(pygame.transform.scale(img, (T, 28)))
    return quadros


# no .exe, o progresso é salvo ao lado do programa (e não na pasta temporária)
PASTA = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, "frozen", False) else __file__))
ARQUIVO_CONFIG = os.path.join(PASTA, "config.json")


def carregar_config():
    cfg = {"musica": 5, "efeitos": 7, "tela_cheia": False, "maximizada": False, "tremor": True, "poeira": True,
           "chao": True, "fps": False, "k_esquerda": pygame.K_a, "k_direita": pygame.K_d,
           "k_pular": pygame.K_SPACE, "k_correr": pygame.K_LSHIFT}
    try:
        with open(ARQUIVO_CONFIG, encoding="utf-8") as f:
            cfg.update(json.load(f))
    except (OSError, ValueError):
        pass
    return cfg


def criar_som(notas, duracao, volume=0.25):
    """Som estilo 8 bits: uma onda quadrada para cada frequência (0 = silêncio)."""
    taxa, _, canais = pygame.mixer.get_init()
    dados = bytearray()
    for freq in notas:
        total = int(taxa * duracao)
        for i in range(total):
            valor = 0
            if freq:
                valor = int(32767 * volume * (1 - i / total))
                if (i * freq * 2 // taxa) % 2:
                    valor = -valor
            dados += valor.to_bytes(2, "little", signed=True) * canais
    return pygame.mixer.Sound(buffer=bytes(dados))


# cada música: (duração de cada passo, melodia, baixo). Números são notas MIDI e 0 é pausa.
MUSICAS = {
    "menu": (0.14, [72, 0, 76, 79, 84, 0, 79, 76, 74, 0, 77, 81, 86, 0, 81, 77,
                    76, 0, 79, 83, 84, 83, 79, 0, 77, 76, 74, 71, 72, 0, 72, 0],
             [48, 55, 48, 55, 50, 57, 50, 57, 52, 59, 52, 59, 43, 50, 48, 55]),
    "fase0": (0.12, [67, 67, 0, 67, 69, 71, 0, 74, 72, 71, 69, 0, 67, 0, 62, 0,
                     64, 67, 72, 0, 71, 67, 64, 0, 69, 71, 72, 74, 71, 0, 67, 0],
              [43, 50, 43, 50, 45, 52, 38, 45, 48, 55, 48, 55, 50, 57, 43, 50]),
    "fase1": (0.11, [69, 72, 76, 72, 69, 72, 77, 76, 74, 0, 71, 0, 67, 71, 74, 0,
                     72, 0, 69, 72, 76, 0, 81, 79, 77, 76, 74, 72, 71, 0, 68, 0],
              [45, 45, 41, 41, 43, 43, 43, 43, 45, 45, 48, 48, 41, 41, 40, 40]),
    "opcoes": (0.22, [72, 0, 79, 0, 76, 0, 74, 0, 69, 0, 76, 0, 72, 0, 0, 0,
                      65, 0, 72, 0, 69, 0, 71, 0, 67, 0, 74, 0, 71, 0, 0, 0],
               [48, 0, 52, 0, 45, 0, 48, 0, 41, 0, 45, 0, 43, 0, 47, 0]),
    "morte": (0.24, [76, 0, 75, 0, 74, 0, 72, 71, 69, 0, 0, 0, 64, 0, 0, 0,
                     74, 0, 72, 0, 71, 0, 69, 68, 69, 0, 0, 0, 0, 0, 0, 0],
              [45, 0, 45, 0, 41, 0, 40, 0, 38, 0, 38, 0, 40, 0, 45, 0]),
    "espaguete": (0.13, [72, 72, 76, 79, 0, 76, 79, 0, 81, 79, 77, 76, 74, 0, 79, 0,
                         77, 77, 81, 84, 0, 81, 84, 0, 83, 81, 79, 83, 84, 0, 84, 0],
                  [48, 55, 52, 55, 53, 57, 55, 50, 53, 60, 57, 60, 55, 59, 48, 48]),
}


def criar_passo(semente):
    """Barulhinho de pisada na grama: ruído curto e abafado."""
    taxa, _, canais = pygame.mixer.get_init()
    sorte = random.Random(semente)
    total = int(taxa * 0.08)
    dados, suave = bytearray(), 0.0
    for i in range(total):
        suave += (sorte.uniform(-1, 1) - suave) * 0.3
        forca = min(i / (total * 0.1), 1) * (1 - i / total) ** 2
        dados += int(suave * forca * 20000).to_bytes(2, "little", signed=True) * canais
    return pygame.mixer.Sound(buffer=bytes(dados))


def criar_musica(passo, melodia, baixo):
    """Melodia em onda quadrada com um baixo em onda triangular."""
    taxa, _, canais = pygame.mixer.get_init()
    total = int(taxa * passo)
    dados = bytearray()
    for i, nota in enumerate(melodia):
        agudo = 440 * 2 ** ((nota - 69) / 12) if nota else 0
        nota_baixo = baixo[i // 2]
        grave = 440 * 2 ** ((nota_baixo - 69) / 12) if nota_baixo else 0
        for n in range(total):
            valor = 0.0
            if agudo:
                onda = 1 if (n * agudo / taxa) % 1 < 0.5 else -1
                valor += onda * 0.09 * (1 - 0.7 * n / total)
            if grave:
                fase = ((n + (i % 2) * total) * grave / taxa) % 1
                valor += (4 * abs(fase - 0.5) - 1) * 0.16
            dados += int(valor * 32767).to_bytes(2, "little", signed=True) * canais
    return pygame.mixer.Sound(buffer=bytes(dados))


CATEGORIAS = {
    None: [("Áudio", "cat:Áudio"), ("Gráficos", "cat:Gráficos"), ("Controles", "cat:Controles"),
           ("Voltar", "voltar")],
    "Áudio": [("Música", "musica"), ("Efeitos", "efeitos"), ("Voltar", "voltar")],
    "Gráficos": [("Tela cheia", "tela_cheia"), ("Janela cheia", "maximizada"), ("Tremor da tela", "tremor"), ("Poeira", "poeira"),
                 ("Chão macio", "chao"), ("Mostrar FPS", "fps"), ("Voltar", "voltar")],
    "Controles": [("Tecla: esquerda", "k_esquerda"), ("Tecla: direita", "k_direita"),
                  ("Tecla: pular", "k_pular"), ("Tecla: correr", "k_correr"), ("Voltar", "voltar")],
}


PAUSA = ("CONTINUAR", "OPÇÕES", "REINICIAR FASE", "MENU PRINCIPAL")


class Jogo:
    rosto_hud = None

    def __init__(self):
        pygame.mixer.pre_init(44100, -16, 1, 512)
        pygame.init()
        self.cfg = carregar_config()
        self.item, self.categoria, self.esperando_tecla = 0, None, None
        self.iniciar_audio()
        pygame.display.set_caption("Aventura de Plataforma")
        self.tela = pygame.display.set_mode((LARGURA, ALTURA), pygame.SCALED | pygame.RESIZABLE)
        if self.cfg["tela_cheia"]:
            pygame.display.toggle_fullscreen()
        elif self.cfg["maximizada"]:
            self.aplicar_janela()
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.Font(None, 16)
        self.fonte_grande = pygame.font.Font(None, 22)
        folha = pygame.image.load(io.BytesIO(base64.b64decode(SPRITE)), "s.png").convert_alpha()
        w, h = folha.get_width() // 9, folha.get_height()
        self.quadros = [pygame.transform.scale(folha.subsurface((i * w, 0, w, h)), (w * 2, h * 2)) for i in range(9)]
        self.escorpioes = [criar_escorpiao(p) for p in PATAS]
        self.terra, self.grama = criar_bloco(False), criar_bloco(True)
        self.prato = criar_espaguete()
        self.ceu, self.nuvem = criar_ceu(), criar_nuvem()
        self.moeda_quadros = criar_moedas()
        self.espinho_quadros = criar_espinhos()
        self.controles, self.analogico_solto = {}, True
        self.origem_opcoes, self.item_pausa, self.foto = "menu", 0, None
        self.botoes_pausa = [pygame.Rect(LARGURA // 2 - 150, 130 + i * 70, 300, 52) for i in range(len(PAUSA))]
        self.novo_jogo()
        self.abrir_menu()
        self.botoes = [pygame.Rect(LARGURA // 2 - 120, y, 240, 54) for y in (200, 265, 330)]

    def direcao_controle(self):
        """-1 esquerda, 1 direita, 0 parado (analógico ou direcional)."""
        for c in self.controles.values():
            x = c.get_axis(0) if c.get_numaxes() else 0
            if c.get_numhats() and c.get_hat(0)[0]:
                x = c.get_hat(0)[0]
            if c.get_numbuttons() > 14:  # alguns controles usam botões no direcional
                x = c.get_button(14) - c.get_button(13) or x
            if abs(x) > 0.35:
                return 1 if x > 0 else -1
        return 0

    def traduzir(self, ev):
        """Transforma comandos do controle nas teclas que o jogo já entende."""
        tecla = None
        if ev.type == pygame.JOYDEVICEADDED:
            controle = pygame.joystick.Joystick(ev.device_index)
            self.controles[controle.get_instance_id()] = controle
        elif ev.type == pygame.JOYDEVICEREMOVED:
            self.controles.pop(ev.instance_id, None)
        elif ev.type == pygame.JOYBUTTONDOWN:
            if ev.button == 0:  # A no Xbox, X no PlayStation
                if self.estado == "jogando":
                    tecla = self.cfg["k_pular"]
                elif self.estado == "fim" or (self.estado == "vitoria" and self.venceu):
                    tecla = pygame.K_r
                else:
                    tecla = pygame.K_RETURN
            elif ev.button in (6, 7):  # Start / Options
                tecla = pygame.K_p if self.estado in ("jogando", "pausa") else pygame.K_m
            elif ev.button == 1 and self.estado in ("opcoes", "pausa", "mapa", "dificuldade"):
                tecla = pygame.K_ESCAPE
            elif ev.button in (11, 12, 13, 14) and self.estado in ("menu", "opcoes", "pausa", "mapa", "dificuldade"):
                tecla = {11: pygame.K_UP, 12: pygame.K_DOWN, 13: pygame.K_LEFT, 14: pygame.K_RIGHT}[ev.button]
        elif self.estado in ("menu", "opcoes", "pausa", "mapa", "dificuldade"):
            if ev.type == pygame.JOYHATMOTION and ev.value != (0, 0):
                x, y = ev.value
                tecla = (pygame.K_UP if y > 0 else pygame.K_DOWN) if y else (pygame.K_RIGHT if x > 0 else pygame.K_LEFT)
            elif ev.type == pygame.JOYAXISMOTION and ev.axis in (0, 1):
                if abs(ev.value) > 0.6 and self.analogico_solto:
                    negativo, positivo = ((pygame.K_LEFT, pygame.K_RIGHT) if ev.axis == 0
                                          else (pygame.K_UP, pygame.K_DOWN))
                    tecla, self.analogico_solto = (positivo if ev.value > 0 else negativo), False
                elif abs(ev.value) < 0.3:
                    self.analogico_solto = True
        return ev if tecla is None else pygame.event.Event(pygame.KEYDOWN, key=tecla)

    def iniciar_audio(self):
        self.sons, self.musicas, self.faixa, self.canal = {}, {}, None, None
        if not pygame.mixer.get_init():  # computador sem saída de áudio
            return
        self.sons = {"pulo": criar_som((330, 494, 659), 0.04), "moeda": criar_som((988, 1319), 0.06),
                     "pisar": criar_som((220, 147), 0.07), "morte": criar_som((392, 330, 262, 196), 0.13),
                     "vitoria": criar_som((523, 659, 784, 1047), 0.14), "clique": criar_som((660,), 0.04)}
        self.sons["passo0"], self.sons["passo1"] = criar_passo(1), criar_passo(2)
        self.musicas = {nome: criar_musica(*dados) for nome, dados in MUSICAS.items()}
        pygame.mixer.set_reserved(1)  # um canal só para a música
        self.canal = pygame.mixer.Channel(0)

    def atualizar_musica(self):
        if not self.canal:
            return
        if self.estado == "opcoes":
            faixa = "opcoes"
        elif self.estado in ("morto", "fim"):
            faixa = "morte"
        elif self.estado in ("comendo", "vitoria"):
            faixa = "espaguete"
        elif self.estado == "menu" or (self.estado == "transicao" and self.do_menu and self.tempo < 40):
            faixa = "menu"
        else:
            faixa = f"fase{self.fase}"
        if faixa != self.faixa:
            self.faixa = faixa
            self.canal.play(self.musicas[faixa], loops=-1, fade_ms=300)
        self.canal.set_volume(self.cfg["musica"] / 10)

    def tocar(self, nome):
        if nome in self.sons:
            self.sons[nome].set_volume(self.cfg["efeitos"] / 10)
            self.sons[nome].play()

    def aplicar_janela(self):
        """Janela cheia: maximizada, com a barra de título do Windows."""
        janela = pygame.Window.from_display_module()
        if self.cfg["maximizada"]:
            janela.maximize()
        else:
            janela.restore()

    def salvar_config(self):
        try:
            with open(ARQUIVO_CONFIG, "w", encoding="utf-8") as f:
                json.dump(self.cfg, f)
        except OSError:
            pass

    def ajustar(self, passo):
        chave = CATEGORIAS[self.categoria][self.item][1]
        if chave in ("musica", "efeitos"):
            self.cfg[chave] = max(0, min(10, self.cfg[chave] + passo))
        elif chave == "voltar" or chave.startswith("cat:"):
            return
        elif not chave.startswith("k_"):
            self.cfg[chave] = not self.cfg[chave]
            if chave == "tela_cheia":
                if self.cfg["tela_cheia"]:  # os dois modos não ficam ligados juntos
                    self.cfg["maximizada"] = False
                pygame.display.toggle_fullscreen()
                if not self.cfg["tela_cheia"]:
                    self.aplicar_janela()
            elif chave == "maximizada":
                if self.cfg["maximizada"] and self.cfg["tela_cheia"]:
                    self.cfg["tela_cheia"] = False
                    pygame.display.toggle_fullscreen()
                self.aplicar_janela()
        self.tocar("clique")
        self.salvar_config()

    def confirmar(self):
        chave = CATEGORIAS[self.categoria][self.item][1]
        if chave == "voltar":
            self.voltar()
        elif chave.startswith("cat:"):
            self.categoria, self.item = chave[4:], 0
            self.tocar("clique")
        elif chave.startswith("k_"):
            self.esperando_tecla = chave
        else:
            self.ajustar(1)

    def voltar(self):
        self.tocar("clique")
        if self.categoria is None:
            self.estado = self.origem_opcoes
        else:
            anterior = [chave for _, chave in CATEGORIAS[None]].index("cat:" + self.categoria)
            self.categoria, self.item = None, anterior

    def linha_em(self, pos):
        i = (pos[1] - 100) // 48
        return i if 0 <= i < len(CATEGORIAS[self.categoria]) and abs(pos[0] - LARGURA // 2) <= 250 else None

    def evento_opcoes(self, ev):
        if ev.type == pygame.KEYDOWN:
            if self.esperando_tecla:
                reservadas = (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_m, pygame.K_r, pygame.K_p)
                if ev.key not in reservadas:
                    self.cfg[self.esperando_tecla] = ev.key
                    self.salvar_config()
                self.esperando_tecla = None
            elif ev.key in (pygame.K_UP, pygame.K_w):
                self.item = (self.item - 1) % len(CATEGORIAS[self.categoria])
            elif ev.key in (pygame.K_DOWN, pygame.K_s):
                self.item = (self.item + 1) % len(CATEGORIAS[self.categoria])
            elif ev.key in (pygame.K_LEFT, pygame.K_a):
                self.ajustar(-1)
            elif ev.key in (pygame.K_RIGHT, pygame.K_d):
                self.ajustar(1)
            elif ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                self.confirmar()
            elif ev.key == pygame.K_ESCAPE:
                self.voltar()
            elif ev.key == pygame.K_m:
                self.estado = "menu"
        elif ev.type == pygame.MOUSEMOTION and self.linha_em(ev.pos) is not None:
            self.item = self.linha_em(ev.pos)
        elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button in (1, 3) and self.linha_em(ev.pos) is not None:
            self.item = self.linha_em(ev.pos)
            if CATEGORIAS[self.categoria][self.item][1] in ("musica", "efeitos"):
                self.ajustar(1 if ev.button == 1 else -1)
            else:
                self.confirmar()

    def desenhar_opcoes(self):
        t, agora, meio = self.tela, pygame.time.get_ticks(), LARGURA // 2
        self.desenhar_fundo(agora // 15)
        self.cartao((meio - 275, 16, 550, 422), (52, 34, 82), 22)
        self.cartao((meio - 150, 24, 300, 62), (222, 60, 70), 16)
        self.texto((self.categoria or "Opções").upper(), self.fonte_grande, 33)
        for i, (nome, chave) in enumerate(CATEGORIAS[self.categoria]):
            y, marcado = 100 + i * 48, i == self.item
            r = pygame.Rect(meio - 250, y, 500, 40)
            if marcado:
                r = r.inflate(14 + int(math.sin(agora / 160) * 4), 4)
            self.cartao(r, (255, 176, 46) if marcado else (96, 72, 138), 12)
            if marcado:
                moeda = self.moeda_quadros[(agora // 130) % 6]
                t.blit(moeda, moeda.get_rect(center=(r.left - 4, r.centery)))
            meio_y = y + 11
            if chave.startswith("cat:") or chave == "voltar":
                self.texto(nome, self.fonte, meio_y)  # botões ficam centralizados
                continue
            self.texto(nome, self.fonte, meio_y, meio - 230)
            if chave in ("musica", "efeitos"):
                for n in range(10):
                    cor = (110, 230, 120) if n < self.cfg[chave] else (55, 40, 80)
                    pygame.draw.rect(t, cor, (meio + 66 + n * 16, y + 28 - 8 - n * 2, 11, 8 + n * 2), border_radius=3)
            elif chave.startswith("k_"):
                valor = "aperte..." if self.esperando_tecla == chave else pygame.key.name(self.cfg[chave]).upper()
                self.cartao((meio + 66, y + 5, 164, 30), (45, 30, 70), 7)
                self.texto(valor, self.fonte, meio_y, meio + 78)
            else:  # botão de liga e desliga
                ligado = self.cfg[chave]
                pygame.draw.rect(t, (80, 200, 100) if ligado else (60, 46, 86), (meio + 166, y + 7, 64, 26), border_radius=13)
                pygame.draw.circle(t, (255, 255, 255), (meio + (217 if ligado else 179), y + 20), 11)
        self.texto("Setas mudam | Enter escolhe | Esc volta", self.fonte, 452)

    def cartao(self, rect, cor, canto=12):
        """Caixa arredondada com sombra, contorno e um brilho em cima."""
        t, r = self.tela, pygame.Rect(rect)
        pygame.draw.rect(t, (25, 16, 40), r.move(0, 5), border_radius=canto)
        pygame.draw.rect(t, cor, r, border_radius=canto)
        brilho = [min(c + 40, 255) for c in cor]
        pygame.draw.rect(t, brilho, (r.x + canto, r.y + 4, r.width - 2 * canto, 3), border_radius=2)
        pygame.draw.rect(t, (25, 16, 40), r, 3, border_radius=canto)

    def desenhar_coracao(self, x, y, cheio, escala):
        formato = [".kk.kk.", "kwrkrrk", "krrrrrk", ".krrrk.", "..krk..", "...k..."]
        cores = {"k": (25, 16, 40), "r": (235, 50, 70) if cheio else (80, 66, 100),
                 "w": (255, 170, 180) if cheio else (110, 95, 130)}
        for j, linha in enumerate(formato):
            for i, c in enumerate(linha):
                if c in cores:
                    self.tela.fill(cores[c], (x + i * escala, y + j * escala, escala, escala))

    def desenhar_hud(self):
        t, agora = self.tela, pygame.time.get_ticks()
        # retrato e corações
        self.cartao((34, 16, 50 + 28 * self.vidas_max(), 46), (62, 42, 96), 14)
        pygame.draw.circle(t, (25, 16, 40), (40, 42), 32)
        pygame.draw.circle(t, (255, 190, 40), (40, 42), 29)
        pygame.draw.circle(t, (120, 190, 240), (40, 42), 25)
        rosto = self.rosto_hud or self.quadros[0]  # o retrato não dorme junto
        t.blit(rosto.subsurface((0, 0, rosto.get_width(), 34)), (18, 23))
        muitas = self.vidas > self.vidas_max()
        if muitas:  # passou do limite de corações: mostra o número
            self.desenhar_coracao(78, 30, True, 3)
            self.texto(f"x{self.vidas}", self.fonte, 29, 106)
        for i in range(0 if muitas else self.vidas_max()):
            pulsa = self.vidas == 1 and i == 0 and (agora // 250) % 2
            self.desenhar_coracao(78 + i * 28, 30 - pulsa * 2, i < self.vidas, 4 if pulsa else 3)
        # moedas
        self.cartao((16, 84, 112, 36), (62, 42, 96), 18)
        moeda = self.moeda_quadros[(agora // 160) % 6]
        t.blit(moeda, moeda.get_rect(center=(36, 102)))
        self.texto(f"{self.moedas_pegas:03d}", self.fonte, 92, 56)
        # pontos, com uma estrela
        pontos = f"{self.pontos:06d}"
        largura = self.fonte.size(pontos)[0] * 2
        x = LARGURA - largura - 66
        self.cartao((x, 16, largura + 52, 40), (62, 42, 96), 18)
        estrela = [(x + 24 + math.cos(a * math.pi / 5 - math.pi / 2) * (12 if a % 2 == 0 else 5),
                    36 + math.sin(a * math.pi / 5 - math.pi / 2) * (12 if a % 2 == 0 else 5)) for a in range(10)]
        pygame.draw.polygon(t, (255, 214, 60), estrela)
        self.texto(pontos, self.fonte, 26, x + 42)

    def mostrar(self):
        if self.cfg["fps"]:
            self.texto(f"FPS {self.relogio.get_fps():.0f}", self.fonte, ALTURA - 24, LARGURA - 90)
        pygame.display.flip()

    def apertando_baixo(self):
        teclas = pygame.key.get_pressed()
        usadas = [self.cfg[c] for c in ("k_esquerda", "k_direita", "k_pular", "k_correr")]
        baixo = teclas[pygame.K_DOWN] or (teclas[pygame.K_s] and pygame.K_s not in usadas)
        for c in self.controles.values():
            baixo = (baixo or (c.get_numhats() > 0 and c.get_hat(0)[1] == -1)
                     or (c.get_numaxes() > 1 and c.get_axis(1) > 0.6)
                     or (c.get_numbuttons() > 12 and c.get_button(12)))
        return bool(baixo)

    def agachar(self, quer):
        """Troca a altura do personagem, sem levantar se houver um bloco em cima."""
        j = self.jogador
        if quer == self.agachado:
            return
        novo = pygame.Rect(j.x, j.bottom - (36 if quer else 54), j.width, 36 if quer else 54)
        if quer or not any(novo.colliderect(b) for b in self.blocos):
            self.jogador, self.agachado = novo, quer

    def derrotar(self, inimigo):
        r, v = inimigo
        self.inimigos.remove(inimigo)
        lado = 1 if r.centerx >= self.jogador.centerx else -1
        # [x, chão, direção, virado, idade]
        self.vencidos.append([r.centerx, r.bottom, lado, v < 0, 0])

    def desenhar_vencidos(self, cam):
        t = self.tela
        for x, chao, lado, virado, idade in self.vencidos:
            img = pygame.transform.flip(self.escorpioes[0], virado, False)
            x -= cam
            if idade < 10:  # esmagado, piscando em branco
                img = pygame.transform.scale(img, (66, 14))
                if idade % 4 < 2:
                    img.fill((200, 200, 200), special_flags=pygame.BLEND_RGB_ADD)
                t.blit(img, img.get_rect(midbottom=(x, chao)))
            else:  # sai voando e girando de barriga para cima
                n = idade - 10
                centro = (x + lado * 4 * n, chao - 20 - 11 * n + 0.45 * n * n)
                img = pygame.transform.rotate(img, -lado * 22 * n)
                t.blit(img, img.get_rect(center=centro))
            if idade < 30:  # estrelas explodindo para todos os lados
                for i in range(6):
                    ang = i * math.tau / 6 + idade / 12
                    sx, sy = x + math.cos(ang) * idade * 3, chao - 20 + math.sin(ang) * idade * 2.2
                    tam = max(8 - idade // 4, 2)
                    cor = (255, 240, 90) if i % 2 else (255, 255, 255)
                    pygame.draw.line(t, cor, (sx - tam, sy), (sx + tam, sy), 3)
                    pygame.draw.line(t, cor, (sx, sy - tam), (sx, sy + tam), 3)
            if idade < 45:
                self.texto("+50", self.fonte, chao - 60 - idade, int(x) - 20)

    def pausar(self):
        self.foto = self.tela.copy()  # guarda a cena para aparecer atrás do menu
        self.estado, self.item_pausa = "pausa", 0
        self.tocar("clique")

    def escolher_pausa(self):
        self.tocar("clique")
        if self.item_pausa == 0:
            self.estado, self.buffer = "jogando", 0
        elif self.item_pausa == 1:
            self.estado, self.item, self.categoria = "opcoes", 0, None
            self.origem_opcoes = "pausa"
        elif self.item_pausa == 2:
            self.pontos, self.moedas_pegas = self.pontos_inicio, self.moedas_inicio
            self.carregar_fase()
            self.estado = "jogando"
        else:
            self.abrir_menu()

    def evento_pausa(self, ev):
        if ev.type == pygame.KEYDOWN:
            if ev.key in (pygame.K_UP, pygame.K_w, pygame.K_DOWN, pygame.K_s):
                passo = -1 if ev.key in (pygame.K_UP, pygame.K_w) else 1
                self.item_pausa = (self.item_pausa + passo) % len(PAUSA)
                self.tocar("clique")
            elif ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                self.escolher_pausa()
            elif ev.key in (pygame.K_ESCAPE, pygame.K_p):
                self.estado, self.buffer = "jogando", 0
            elif ev.key == pygame.K_m:
                self.abrir_menu()
        elif ev.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
            for i, botao in enumerate(self.botoes_pausa):
                if botao.collidepoint(ev.pos):
                    self.item_pausa = i
                    if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                        self.escolher_pausa()

    def desenhar_pausa(self):
        t = self.tela
        t.blit(self.foto, (0, 0))
        veu = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        veu.fill((20, 10, 40, 170))
        t.blit(veu, (0, 0))
        self.texto("PAUSADO", self.fonte_grande, 50)
        for i, (botao, nome) in enumerate(zip(self.botoes_pausa, PAUSA)):
            marcado = i == self.item_pausa
            r = botao.inflate(20, 6) if marcado else botao
            pygame.draw.rect(t, (35, 25, 50), r.move(0, 6))
            pygame.draw.rect(t, (255, 190, 40) if marcado else (120, 100, 160), r)
            pygame.draw.rect(t, (35, 25, 50), r, 4)
            self.texto(nome, self.fonte, r.y + r.height // 2 - 10)

    def caixa_hud(self, x, y, largura, altura):
        caixa = pygame.Surface((largura, altura), pygame.SRCALPHA)
        caixa.fill((35, 25, 50, 190))
        self.tela.blit(caixa, (x, y))
        pygame.draw.rect(self.tela, (255, 190, 40), (x, y, largura, altura), 3)

    def escolher(self):
        if self.opcao == 0:
            self.estado, self.tempo, self.do_menu = "transicao", 0, True
        elif self.opcao == 1:
            self.estado, self.item, self.categoria = "opcoes", 0, None
            self.origem_opcoes = "menu"
        else:
            pygame.quit()
            sys.exit()

    def abrir_menu(self):
        self.estado, self.opcao, self.do_menu = "menu", 0, False
        self.painel_y, self.painel_vy, self.tremor = -ALTURA, 0.0, 0

    def desenhar_menu(self):
        # o menu é desenhado num painel, que cai de cima e bate no chão
        tela, painel = self.tela, pygame.Surface((LARGURA, ALTURA))
        self.tela = t = painel
        agora = pygame.time.get_ticks()
        self.desenhar_fundo(agora // 15)
        for x in range(0, LARGURA, T):
            t.blit(self.grama, (x, 400))
            t.blit(self.terra, (x, 440))

        balanco = abs((agora // 140) % 8 - 4) * 2
        self.texto("AVENTURA DO", self.fonte_grande, 40 + balanco)
        self.texto("ESPAGUETE", self.fonte_grande, 95 + balanco)

        for i, (botao, nome) in enumerate(zip(self.botoes, ("JOGAR", "OPÇÕES", "SAIR"))):
            marcado = i == self.opcao
            r = botao.inflate(20, 6) if marcado else botao
            pygame.draw.rect(t, (35, 25, 50), r.move(0, 6))
            pygame.draw.rect(t, (255, 190, 40) if marcado else (120, 100, 160), r)
            pygame.draw.rect(t, (35, 25, 50), r, 4)
            self.texto(nome, self.fonte, r.y + r.height // 2 - 10)
            if marcado:
                moeda = self.moeda_quadros[(agora // 160) % 6]
                for x in (r.left - 24, r.right + 24):
                    t.blit(moeda, moeda.get_rect(center=(x, r.centery)))

        quadro = self.quadros[(agora // 180) % 2]
        quadro = pygame.transform.scale(quadro, (quadro.get_width() * 2, quadro.get_height() * 2))
        t.blit(quadro, quadro.get_rect(midbottom=(130, 402)))
        prato = pygame.transform.scale(self.prato, (120, 68))
        t.blit(prato, prato.get_rect(midbottom=(LARGURA - 130, 402 - balanco * 2)))
        self.texto("Use as setas, o mouse ou o controle", self.fonte, 440)

        self.tela = tela
        tela.fill((0, 0, 0))
        tela.blit(painel, (0, int(self.painel_y)))
        if self.tremor and self.cfg["tremor"]:
            tela.scroll(random.randint(-self.tremor, self.tremor), random.randint(-self.tremor, self.tremor))

    def desenhar_cortina(self):
        if self.estado == "transicao":
            borda = LARGURA * self.tempo // 40
            if self.tempo <= 40:
                self.tela.fill((0, 0, 0), (0, 0, borda, ALTURA))
            else:
                self.tela.fill((0, 0, 0), (borda - LARGURA, 0, 2 * LARGURA - borda, ALTURA))

    def desenhar_fundo(self, cam):
        t = self.tela
        t.blit(self.ceu, (0, 0))
        agora = pygame.time.get_ticks()

        # sol com raios que pulsam
        sol = (LARGURA - 110, 85)
        pulso = abs((agora // 120) % 10 - 5)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7), (-0.7, -0.7)):
            inicio = (sol[0] + dx * 48, sol[1] + dy * 48)
            fim = (sol[0] + dx * (62 + pulso), sol[1] + dy * (62 + pulso))
            pygame.draw.line(t, (255, 224, 90), inicio, fim, 6)
        pygame.draw.circle(t, (255, 224, 90), sol, 40)
        pygame.draw.circle(t, (255, 244, 160), sol, 30)

        # nuvens andando sozinhas
        for x, y, vel, fator in ((0, 40, 20, 0.10), (330, 110, 12, 0.07), (620, 60, 28, 0.15), (900, 150, 16, 0.12)):
            pos = (x + agora * vel / 1000 - cam * fator) % (LARGURA + 320) - 160
            t.blit(self.nuvem, (int(pos), y))

        # morros, mais lentos que o chão para dar profundidade
        for fator, cor, raio, espaco in ((0.25, (140, 205, 150), 170, 290), (0.5, (105, 180, 110), 120, 230)):
            desloc = int(cam * fator) % espaco
            for i in range(-1, LARGURA // espaco + 3):
                pygame.draw.circle(t, cor, (i * espaco - desloc, ALTURA - 20), raio)

    def nivel(self):
        return self.cfg.get("dificuldade", 1)

    def vidas_max(self):
        return (5, 3, 2)[self.nivel()]

    def novo_jogo(self):
        self.fase, self.vidas, self.pontos, self.estado = 0, 3, 0, "jogando"
        self.moedas_pegas = 0
        self.carregar_fase()

    def carregar_fase(self):
        self.pontos_inicio, self.moedas_inicio = self.pontos, self.moedas_pegas
        f = FASES[self.fase]
        self.largura = f["largura"] * T
        vazios = {x for ini, n in f["buracos"] for x in range(ini, ini + n)}
        self.blocos = [pygame.Rect(x * T, y * T, T, T)
                       for x in range(f["largura"]) if x not in vazios for y in (10, 11)]
        self.moedas = []
        for px, py, n in f["plataformas"]:
            for x in range(px, px + n):
                self.blocos.append(pygame.Rect(x * T, py * T, T, T))
                self.moedas.append(pygame.Rect(x * T + 10, (py - 1) * T + 10, 20, 20))
        for ini, n in f["buracos"]:
            self.moedas.append(pygame.Rect((ini + n // 2) * T + 10, 7 * T + 10, 20, 20))
        self.espinhos = [pygame.Rect(x * T, 10 * T - 28, T, 28) for x in f["espinhos"]]
        self.chegada = pygame.Rect((f["largura"] - 3) * T, 7 * T, T, 3 * T)
        self.renascer()

    def renascer(self):
        # os inimigos voltam para o lugar de origem toda vez que a fase recomeça
        self.vencidos, self.pisao = [], 0  # pisao: tempo para acertar outro bicho no mesmo pulo
        self.inimigos = [[pygame.Rect(x * T, 10 * T - 40, 48, 40), 2] for x in FASES[self.fase]["inimigos"]]
        self.jogador = pygame.Rect(80, 10 * T - 54, 30, 54)
        self.esquerda, self.andando, self.passo = False, False, 0
        self.correndo = False
        self.agachado, self.barrigada, self.deitado, self.baque, self.baixo_antes = False, False, 0, 0, False
        self.vy, self.no_chao, self.coyote, self.buffer = 0, True, 0, 0
        self.poeira, self.amassado = [], 0
        self.afunda, self.afunda_x, self.afunda_y = 0.0, self.jogador.centerx, self.jogador.bottom

    def morrer(self):
        self.vidas -= 1
        self.tocar("morte")
        self.estado, self.tempo = "morrendo", 0
        self.poeira = []
        # o personagem é jogado para cima antes de despencar
        self.queda_y, self.queda_vy = min(self.jogador.centery, ALTURA - 20), -13.0

    def animar_morte(self):
        self.tempo += 1
        if self.estado == "morrendo":
            if self.tempo > 12:  # pausa dramática antes de cair
                self.queda_vy += 0.7
                self.queda_y += self.queda_vy
            if self.queda_y > ALTURA + 80:
                self.estado = "fim" if self.vidas <= 0 else "morto"
                self.painel_y, self.painel_vy, self.tremor = -ALTURA, 0.0, 0
            return
        self.cair_painel()

    def cair_painel(self):
        self.tremor = max(self.tremor - 1, 0)
        self.painel_vy += 2.0
        self.painel_y += self.painel_vy
        if self.painel_y >= 0:
            if self.painel_vy > 8:
                self.tremor = int(self.painel_vy // 2)  # impacto!
            self.painel_y = 0
            self.painel_vy = -self.painel_vy * 0.3 if self.painel_vy > 6 else 0.0

    def enfeitar_vitoria(self, painel):
        self.desenhar_luzes(painel)
        self.texto("ESPAGUETE!", self.fonte_grande, 40)
        self.texto("Você venceu!" if self.venceu else f"Fase {nome_fase(self.fase)} completa!", self.fonte_grande, 260)
        self.texto(f"Vidas: {self.vidas}", self.fonte, 325)
        self.texto(f"Pontos: {self.pontos}", self.fonte, 355)
        self.texto("Aperte R para jogar de novo" if self.venceu else "Aperte Enter para continuar", self.fonte, 405)

    def desenhar_luzes(self, painel):
        agora = pygame.time.get_ticks()
        painel.fill((60, 24, 70, 245))
        cx, cy = LARGURA // 2, 175

        # holofotes girando atrás do prato
        for i in range(10):
            ang = agora / 1500 + i * math.tau / 10
            pontas = [(cx + math.cos(ang + d) * 600, cy + math.sin(ang + d) * 600) for d in (-0.13, 0.13)]
            pygame.draw.polygon(painel, (120, 66, 100), [(cx, cy), *pontas])
        pygame.draw.circle(painel, (255, 214, 110), (cx, cy), 78 + abs((agora // 100) % 12 - 6))

        prato = pygame.transform.scale(self.prato, (144, 81))
        painel.blit(prato, prato.get_rect(center=(cx, cy)))

        # lâmpadas piscando em volta da tela
        cores = ((255, 80, 80), (255, 220, 60), (90, 230, 120), (90, 180, 255))
        lugares = [(x, y) for x in range(20, LARGURA, 40) for y in (14, ALTURA - 26)]
        lugares += [(x, y) for y in range(54, ALTURA - 40, 40) for x in (20, LARGURA - 20)]
        for x, y in lugares:
            i = (x + y) // 40 + agora // 200
            acesa = i % 2 == 0
            pygame.draw.circle(painel, cores[i // 2 % 4] if acesa else (110, 90, 120), (x, y), 8 if acesa else 6)

    def desenhar_painel(self):
        tela, painel = self.tela, pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        painel.fill((20, 8, 24, 215))
        painel.fill((200, 40, 55), (0, ALTURA - 12, LARGURA, 12))
        self.tela = painel
        if self.estado in ("vitoria", "transicao"):
            self.enfeitar_vitoria(painel)
        elif self.estado == "morto":
            self.texto("Você morreu!", self.fonte_grande, 160)
            self.texto(f"Vidas restantes: {self.vidas}", self.fonte, 240)
            self.texto("Aperte Enter para renascer", self.fonte, 280)
        else:
            self.texto("Fim de jogo", self.fonte_grande, 180)
            self.texto("Aperte R para jogar de novo", self.fonte, 260)
        self.tela = tela
        tela.blit(painel, (0, int(self.painel_y)))
        if self.tremor and self.cfg["tremor"]:
            tela.scroll(random.randint(-self.tremor, self.tremor), random.randint(-self.tremor, self.tremor))

    def atualizar(self):
        teclas = pygame.key.get_pressed()
        direita = teclas[pygame.K_RIGHT] or teclas[self.cfg["k_direita"]]
        esquerda = teclas[pygame.K_LEFT] or teclas[self.cfg["k_esquerda"]]
        lado = self.direcao_controle()
        direita, esquerda = direita or lado > 0, esquerda or lado < 0
        baixo = self.apertando_baixo()
        if baixo and not self.baixo_antes and not self.no_chao and not self.barrigada:
            self.barrigada, self.vy = True, 3  # começa o mergulho de barriga
            self.tocar("pulo")
        self.baixo_antes = baixo
        self.deitado = max(self.deitado - 1, 0)
        self.agachar(baixo and self.no_chao and not self.deitado)
        if self.deitado:
            direita = esquerda = False
        if self.deitado or self.agachado:
            self.buffer = 0
        j = self.jogador

        correndo = (teclas[self.cfg["k_correr"]] or teclas[pygame.K_RSHIFT]
                    or any(c.get_numbuttons() > 2 and c.get_button(2) for c in self.controles.values()))
        self.correndo = correndo and direita != esquerda
        j.x += (direita - esquerda) * (2 if self.agachado else CORRIDA if self.correndo or getattr(self, "pimenta", 0) else VELOCIDADE)
        self.andando = direita != esquerda
        if self.andando:
            self.esquerda = bool(esquerda)
            self.passo += 1
        else:
            self.passo = 0
        for b in self.blocos:
            if j.colliderect(b):
                if direita - esquerda > 0:
                    j.right = b.left
                else:
                    j.left = b.right
        j.left = max(j.left, 0)
        j.right = min(j.right, self.largura)

        # pequena tolerância para o pulo ficar mais gostoso
        self.coyote = 6 if self.no_chao else max(self.coyote - 1, 0)
        self.buffer = max(self.buffer - 1, 0)
        if self.buffer and self.coyote:
            self.vy, self.buffer, self.coyote = PULO, 0, 0
            self.tocar("pulo")

        self.vy = min(self.vy + GRAVIDADE + (1 if self.barrigada else 0), 18 if self.barrigada else 14)
        j.y += round(self.vy)
        estava_no_chao, impacto = self.no_chao, self.vy
        self.no_chao = False
        for b in self.blocos:
            if j.colliderect(b):
                if self.vy > 0:
                    j.bottom, self.no_chao = b.top, True
                else:
                    j.top = b.bottom
                self.vy = 0

        # o chão cede suavemente embaixo dos pés e volta devagar
        if self.no_chao:
            self.afunda_x, self.afunda_y = j.centerx, j.bottom
            if not estava_no_chao and impacto > 3:
                self.afunda = 8.0
        self.afunda += ((5 if self.no_chao else 0) - self.afunda) * 0.15

        self.baque, self.pisao = max(self.baque - 1, 0), max(self.pisao - 1, 0)
        if self.barrigada and self.no_chao:
            self.barrigada, self.deitado, self.baque = False, 22, 12
            self.afunda = 12.0
            self.tocar("pisar")
            for n in range(-6, 7):
                self.poeira.append([j.centerx + n * 6, j.bottom - 3, n * 0.7, -1.6, 24])
            # o impacto derrota os escorpiões que estão bem perto
            for inimigo in self.inimigos[:]:
                r = inimigo[0]
                if abs(r.centerx - j.centerx) < 90 and abs(r.bottom - j.bottom) < 12:
                    self.derrotar(inimigo)
                    self.pontos += 50

        for vencido in self.vencidos:
            vencido[4] += 1
        self.vencidos = [v for v in self.vencidos if v[4] < 75]

        # som dos passos na grama (e ao cair de um pulo)
        intervalo = 8 if self.correndo else 14
        if self.no_chao and self.andando and self.passo % intervalo == 0:
            self.tocar(f"passo{(self.passo // intervalo) % 2}")
        elif self.no_chao and not estava_no_chao and impacto > 3:
            self.tocar("passo0")

        # poeira ao aterrissar e a cada passo
        self.amassado = max(self.amassado - 1, 0)
        if self.no_chao and not estava_no_chao and impacto > 3:
            self.amassado = 8
            for vx in (-3, -2, -1, 1, 2, 3):
                self.poeira.append([j.centerx + vx * 4, j.bottom - 3, vx * 0.8, -1.0, 20])
        elif self.no_chao and self.andando and self.passo % (6 if self.correndo else 16) == 0:
            lado = 1 if self.esquerda else -1
            self.poeira.append([j.centerx + lado * 10, j.bottom - 3, lado * 0.6, -0.5, 14])
        for part in self.poeira:
            part[0] += part[2]
            part[1] += part[3]
            part[3] += 0.08
            part[4] -= 1
        self.poeira = [part for part in self.poeira if part[4] > 0]

        for inimigo in self.inimigos[:]:
            r, v = inimigo
            r.x += v
            frente = (r.right if v > 0 else r.left - 1, r.bottom + 1)
            sem_chao = not any(b.collidepoint(frente) for b in self.blocos)
            bateu = any(r.colliderect(o) for o in self.blocos + self.espinhos)
            area_segura = v < 0 and r.left < 5 * T  # não deixa chegar no ponto de partida
            if sem_chao or bateu or area_segura:
                r.x -= v
                inimigo[1] = -v
            if j.colliderect(r):
                if (self.vy > 0 or self.pisao) and j.bottom - r.top < 30:
                    self.derrotar(inimigo)
                    self.vy, self.barrigada, self.pisao = -9, False, 8
                    self.pontos += 50
                    self.tocar("pisar")
                else:
                    return self.morrer()

        for m in self.moedas[:]:
            if j.colliderect(m):
                self.moedas.remove(m)
                self.pontos += 10
                self.moedas_pegas += 1
                self.tocar("moeda")

        if j.top > ALTURA or any(j.colliderect(e.inflate(-10, -6)) for e in self.espinhos):
            return self.morrer()

        if j.colliderect(self.chegada):
            j.bottom = 10 * T
            self.poeira, self.amassado = [], 0
            self.estado, self.tempo = "comendo", 0
            self.venceu = self.fase + 1 >= len(FASES)

    def animar(self):
        self.tempo += 1
        if self.estado == "comendo" and self.tempo >= 100:
            self.estado, self.tempo = "vitoria", 0
            self.painel_y, self.painel_vy, self.tremor = -ALTURA, 0.0, 0
        elif self.estado == "transicao":
            if self.tempo == 40:
                if self.do_menu:
                    self.novo_jogo()
                    self.estado = "transicao"
                else:
                    self.fase += 1
                    self.carregar_fase()
            if self.tempo >= 80:
                self.estado, self.do_menu = "jogando", False

    def curva(self, x):
        distancia = abs(x - self.afunda_x)
        if distancia >= 90 or not self.cfg["chao"]:
            return 0
        return round(self.afunda * (1 + math.cos(math.pi * distancia / 90)) / 2)

    def texto(self, msg, fonte, y, x=None):
        escala = 3 if fonte is self.fonte_grande else 2

        def pixelar(cor):
            img = fonte.render(msg, False, cor)
            return pygame.transform.scale(img, (img.get_width() * escala, img.get_height() * escala))

        img = pixelar((255, 255, 255))
        x = x if x is not None else (LARGURA - img.get_width()) // 2
        self.tela.blit(pixelar((35, 25, 50)), (x + escala, y + escala))  # sombra
        self.tela.blit(img, (x, y))

    def desenhar(self):
        t = self.tela
        if self.estado == "pausa":
            self.desenhar_pausa()
            self.mostrar()
            return
        if self.estado == "opcoes":
            self.desenhar_opcoes()
            self.mostrar()
            return
        if self.estado == "menu" or (self.estado == "transicao" and self.do_menu and self.tempo < 40):
            self.desenhar_menu()
            self.desenhar_cortina()
            self.mostrar()
            return
        cam = max(0, min(self.jogador.centerx - LARGURA // 2, self.largura - LARGURA))
        self.desenhar_fundo(cam)

        for b in self.blocos:
            img = self.terra if b.y == 11 * T else self.grama
            if b.top != self.afunda_y or abs(b.centerx - self.afunda_x) > 110:
                t.blit(img, (b.x - cam, b.y))
                continue
            for fatia in range(0, T, 4):  # desenha em fatias para formar a curva
                a = self.curva(b.x + fatia + 2)
                pedaco = pygame.transform.scale(img.subsurface((fatia, 0, 4, T)), (4, T - a))
                t.blit(pedaco, (b.x - cam + fatia, b.y + a))
        brilho = self.espinho_quadros[(pygame.time.get_ticks() // 30) % len(self.espinho_quadros)]
        for e in self.espinhos:
            t.blit(brilho, e.move(-cam, 0))
        for m in self.moedas:
            img = self.moeda_quadros[(pygame.time.get_ticks() // 160 + m.x // T) % 6]
            t.blit(img, img.get_rect(center=m.move(-cam, 0).center))
        for r, v in self.inimigos:
            img = self.escorpioes[(pygame.time.get_ticks() // 150) % 2]
            img = pygame.transform.flip(img, v < 0, False)
            t.blit(img, img.get_rect(midbottom=r.move(-cam, 0).midbottom))
        self.desenhar_vencidos(cam)

        pegou = (self.estado == "comendo" or self.estado == "vitoria"
                 or (self.estado == "transicao" and self.tempo < 40))
        if not pegou:
            flutua = abs((pygame.time.get_ticks() // 100) % 8 - 4)
            t.blit(self.prato, self.prato.get_rect(midbottom=(self.chegada.centerx - cam, 10 * T - flutua)))

        j = self.jogador.move(-cam, 0)
        if pegou and self.estado != "vitoria":
            quadro = self.quadros[2]
        elif not self.no_chao:
            quadro = self.quadros[2 if self.vy < 0 else 3]
        else:
            if self.correndo:
                quadro = self.quadros[4 + (self.passo // 4) % 4]
            else:
                quadro = self.quadros[(self.passo // 8) % 2]
        quadro = pygame.transform.flip(quadro, self.esquerda, False)
        if self.estado == "jogando" and (self.barrigada or self.deitado):
            quadro = pygame.transform.rotate(self.quadros[2], -90)  # de barriga, cabeça na frente
            quadro = pygame.transform.flip(quadro, self.esquerda, False)
        elif self.estado == "jogando" and self.agachado:
            quadro = pygame.transform.flip(self.quadros[8], self.esquerda, False)
        elif self.amassado:
            quadro = pygame.transform.scale(quadro, (quadro.get_width() * 6 // 5, quadro.get_height() * 4 // 5))
        desce = self.curva(self.jogador.centerx) if self.no_chao else 0
        if self.estado == "morrendo":
            girando = pygame.transform.rotate(self.quadros[3], (max(self.tempo - 12, 0) * 15) % 360)
            t.blit(girando, girando.get_rect(center=(j.centerx, int(self.queda_y))))
        elif self.estado not in ("morto", "fim"):
            t.blit(quadro, quadro.get_rect(midbottom=(j.centerx, j.bottom + desce)))
        if pegou and self.estado != "vitoria":
            subida = min(self.tempo if self.estado == "comendo" else 30, 30) / 30
            centro = (j.centerx, j.bottom - int(60 * subida))
            t.blit(self.prato, self.prato.get_rect(midbottom=centro))
            if subida == 1:
                pisca = (pygame.time.get_ticks() // 120) % 2 * 6
                for dx, dy in ((-40, -30), (40, -24), (-30, 2), (32, 6), (0, -44)):
                    x, y = centro[0] + dx, centro[1] + dy
                    pygame.draw.line(t, (255, 245, 150), (x - 4 - pisca, y), (x + 4 + pisca, y), 3)
                    pygame.draw.line(t, (255, 245, 150), (x, y - 4 - pisca), (x, y + 4 + pisca), 3)
        for x, y, _, _, vida in (self.poeira if self.cfg["poeira"] else []):
            tam = 4 + vida // 5 * 2
            pygame.draw.rect(t, (236, 222, 196), (int(x) - cam - tam // 2, int(y) - tam // 2, tam, tam))

        if self.estado == "jogando" and self.baque and self.cfg["tremor"]:
            t.scroll(random.randint(-4, 4), random.randint(-self.baque // 2, self.baque // 2))
        self.desenhar_hud()
        saindo = self.estado == "transicao" and self.tempo < 40
        if self.estado in ("morto", "fim", "vitoria") or saindo:
            self.desenhar_painel()
        self.desenhar_cortina()
        self.mostrar()

    def rodar(self):
        while True:
            for ev in pygame.event.get():
                ev = self.traduzir(ev)
                if ev.type == pygame.QUIT or (ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE
                                              and self.estado == "menu"):
                    pygame.quit()
                    sys.exit()
                if self.estado == "pausa":
                    self.evento_pausa(ev)
                    continue
                if self.estado == "jogando" and ev.type == pygame.KEYDOWN and ev.key in (pygame.K_ESCAPE, pygame.K_p):
                    self.pausar()
                    continue
                if self.estado == "opcoes":
                    self.evento_opcoes(ev)
                    continue
                if self.estado == "menu":
                    if ev.type == pygame.KEYDOWN:
                        if ev.key in (pygame.K_UP, pygame.K_w, pygame.K_DOWN, pygame.K_s):
                            self.opcao = (self.opcao + (-1 if ev.key in (pygame.K_UP, pygame.K_w) else 1)) % 3
                            self.tocar("clique")
                        if ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                            self.escolher()
                    if ev.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
                        for i, botao in enumerate(self.botoes):
                            if botao.collidepoint(ev.pos):
                                self.opcao = i
                                if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                                    self.escolher()
                    continue
                if ev.type == pygame.KEYDOWN:
                    if ev.key == pygame.K_m:
                        self.abrir_menu()
                    if ev.key in (self.cfg["k_pular"], pygame.K_UP):
                        self.buffer = 8
                    if ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and self.estado == "morto":
                        self.renascer()
                        self.estado = "jogando"
                    if (ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and self.estado == "vitoria"
                            and not self.venceu and self.painel_y >= 0):
                        self.estado, self.tempo = "transicao", 0
                    if ev.key == pygame.K_r:
                        self.novo_jogo()
            if self.estado == "menu":
                self.cair_painel()
            elif self.estado == "jogando":
                self.atualizar()
            elif self.estado in ("comendo", "transicao"):
                self.animar()
            elif self.estado in ("morrendo", "morto", "fim", "vitoria"):
                self.animar_morte()
            self.atualizar_musica()
            self.desenhar()
            self.relogio.tick(60)


# ===== Estágios, mapa de fases, cutscenes e chefão =====
TEMAS = [  # nome, céu (topo, base), terra, cobertura, morros, frase
    ("CAMPOS", (70, 150, 230), (190, 235, 250), (150, 96, 56), (86, 190, 70), (105, 180, 110), ""),
    ("ÁGUA", (10, 60, 130), (50, 160, 190), (170, 140, 100), (240, 205, 130), (30, 110, 140), "O molho escorreu para o fundo do mar..."),
    ("LAVA", (50, 10, 20), (210, 80, 30), (70, 45, 50), (235, 100, 30), (110, 35, 30), "Está quente como panela no fogo!"),
    ("CASTELO MEDONHO", (8, 6, 20), (60, 30, 80), (75, 72, 90), (135, 130, 155), (25, 18, 40), "A Almôndega Gigante te espera..."),
]


def gerar_fase(n, nivel=1):
    if n == 39:  # arena do chefão
        return {"largura": 22, "buracos": [], "plataformas": [(3, 7, 3), (15, 7, 3)], "espinhos": [], "inimigos": []}
    # d vai de "tranquilo" (0) a "cruel" (1) e sobe a cada fase em todos os níveis
    d = (0.45 * n / 38, n / 38, 0.5 + 0.5 * n / 38)[nivel]
    sorte = random.Random(100 + n)
    f = {"largura": (50 + 3 * n, 70 + 5 * n, 100 + 6 * n)[nivel], "buracos": [], "plataformas": [], "espinhos": [], "inimigos": []}
    # as novidades aparecem aos poucos
    opcoes = ["buraco", "plataforma"]
    if n >= 1 or nivel == 2:
        opcoes += ["inimigo"]
    if n >= 2 or nivel == 2:
        opcoes += ["espinho"]
    if d > 0.25:
        opcoes += ["ponte", "inimigo", "espinho"]
    if d > 0.6:
        opcoes += ["ponte", "dupla"]
    x, anterior = 9, None
    while x < f["largura"] - 16:
        tipo = sorte.choice([o for o in opcoes if o != anterior])
        anterior = tipo
        if tipo == "buraco":
            largura = sorte.randint(2, 2 + round(2 * d))
            f["buracos"].append((x, largura))
        elif tipo == "espinho":
            largura = 1 + (d > 0.3)
            f["espinhos"] += range(x, x + largura)
        elif tipo == "plataforma":
            largura = 8
            f["plataformas"] += [(x, 7, 3), (x + 4, 5, 3)]
        elif tipo == "ponte":  # buraco largo com um apoio no meio
            largura = 7
            f["buracos"].append((x, largura))
            f["plataformas"].append((x + 2, 8, 3 if d < 0.7 else 2))
        elif tipo == "dupla":  # espinho, pouso curto e buraco
            largura = 9
            f["espinhos"] += range(x, x + 2)
            f["buracos"].append((x + 6, 3))
        else:
            largura = 5
            f["inimigos"].append(x + 1)
            if d > 0.25:
                f["inimigos"].append(x + 3)
        folga = (7, 7 - round(4 * d), 3)[nivel]  # chão livre entre um perigo e outro
        x += largura + sorte.randint(folga, folga + 1)
    return f


FASES[:] = [gerar_fase(n) for n in range(40)]


def nome_fase(n):
    return f"{n // 10 + 1}-{n % 10 + 1}"


def bloco_tema(tema, topo):
    _, _, _, terra, capa, _, _ = TEMAS[tema]
    sorte = random.Random(tema)
    img = pygame.Surface((20, 20))
    img.fill(terra)
    for _ in range(28):
        img.fill([max(c - 30, 0) for c in terra], (sorte.randrange(19), sorte.randrange(19), 2, 1))
    if tema == 3:  # tijolos
        for y in (6, 13, 19):
            img.fill((40, 36, 52), (0, y, 20, 1))
            img.fill((40, 36, 52), (5 if y == 13 else 14, y - 6, 1, 6))
    if topo:
        img.fill(capa, (0, 0, 20, 5))
        for x in range(0, 20, 5):
            img.fill(capa, (x + 1, 5, 2, 2))
        img.fill([min(c + 45, 255) for c in capa], (0, 0, 20, 2))
    return pygame.transform.scale(img, (T, T))


def pixels_almondega(boca, pisca):
    """Almôndega 32x32 desenhada pixel a pixel. boca: aberta; pisca: olhos fechados."""
    img, sorte = {}, random.Random(5)
    carocos = [(sorte.randint(5, 26), sorte.randint(8, 28), sorte.randint(2, 3)) for _ in range(14)]
    for x in range(32):
        for y in range(32):
            d = math.hypot(x - 15.5, y - 16.5)
            if d > 15:
                continue
            luz = (x - 10) + (y - 11)
            cor = (182, 100, 54) if luz < 0 else (146, 74, 40) if luz < 17 else (108, 50, 30)
            if any((x - a) ** 2 + (y - b) ** 2 <= r for a, b, r in carocos):
                cor = tuple(c - 28 for c in cor)
            if y < 8 + (x * 7 % 5) // 2 + (3 if x in (7, 8, 23) else 0):  # molho escorrendo
                cor = (232, 74, 48) if y < 5 and x < 17 else (196, 36, 30)
            img[x, y] = (45, 18, 16) if d > 13.6 else cor
    for lado in (9, 19):
        for x in range(lado, lado + 5):
            for y in range(13, 18):
                if not pisca:
                    img[x, y] = (255, 255, 255)
                elif y == 16:
                    img[x, y] = (30, 10, 10)
        if not pisca:
            for x in (lado + 2, lado + 3):
                for y in (15, 16):
                    img[x, y] = (30, 10, 10)
    for i in range(7):  # sobrancelhas bravas
        for x in (8 + i, 23 - i):
            img[x, 10 + i // 2] = img[x, 11 + i // 2] = (30, 10, 10)
    for x in range(10, 22):
        for y in range(21, 27 if boca else 23):
            img[x, y] = (40, 8, 12)
        if x % 3:
            img[x, 21] = (255, 245, 220)
    return img


def pixels_macarrao():
    img = {}
    for x in range(12):
        for y in range(12):
            d = math.hypot(x - 5.5, y - 7)
            if 2 <= d <= 5.6 and y <= 8:
                img[x, y] = (150, 90, 20) if d < 2.8 or d > 4.8 or y == 8 else (255, 240, 150) if d > 3.9 and x < 6 else (250, 196, 60)
    return img


def imagem_pixel(pixels, lado, tamanho):
    img = pygame.Surface((lado, lado), pygame.SRCALPHA)
    for pos, cor in pixels.items():
        img.set_at(pos, cor)
    return pygame.transform.scale(img, (tamanho, tamanho))


# inimigos de cada estágio: (cores, quadro 1, quadro 2). No estágio 1 continuam os escorpiões.
BICHOS = {
    1: ({"k": (60, 10, 20), "r": (228, 60, 60), "o": (255, 130, 100), "w": (255, 255, 255)},  # caranguejo
        ["................", ".kk..........kk.", "krrk........krrk", "kr.k..k..k..k.rk", "krrk.kwk.kwkkrrk",
         ".krk.kkk.kkk.rk.", "..kkkkkkkkkkkk..", "..krooooooorrk..", ".krrrrrrrrrrrrk.", ".krrkwwwwwwkrrk.",
         "..krrkkkkkkrrk..", "...kkkkkkkkkk...", "..k.k.k..k.k.k..", ".k..k.k..k.k..k."],
        ["................", "................", ".kk..........kk.", "krrk..k..k..krrk", "kr.k.kwk.kwkk.rk",
         "krrk.kkk.kkk.rrk", ".krkkkkkkkkkkrk.", "..krooooooorrk..", ".krrrrrrrrrrrrk.", ".krrkwwwwwwkrrk.",
         "..krrkkkkkkrrk..", "...kkkkkkkkkk...", "...kk.k..k.kk...", "..k..k....k..k.."]),
    2: ({"k": (90, 15, 0), "r": (235, 70, 20), "o": (255, 150, 30), "y": (255, 230, 90)},  # bolota de fogo
        ["......r.........", ".....rr....r....", "..r..ror..rr....", "..rr.roor.ror...", "..rorrooorroor..",
         "..rooooooooooor.", ".rooyyooooyyoor.", ".royykyooykyyor.", "rooyykyooykyyoor", "roooyyooooyyooor",
         "rooooooooooooorr", ".rooookkkkooooor", "..rroooooooorr..", "....kkkkkkkk...."],
        [".........r......", "....r....rr.....", "....rr..ror..r..", "...ror.roor.rr..", "..roorroooorror.",
         ".roooooooooooor.", ".rooyyooooyyoor.", ".royykyooykyyor.", "rooyykyooykyyoor", "roooyyooooyyooor",
         "rroooooooooooor.", "rooooookkkkooor.", "..rroooooooorr..", "....kkkkkkkk...."]),
    3: ({"k": (50, 40, 90), "w": (240, 244, 255), "g": (185, 195, 235), "p": (30, 10, 40)},  # fantasma
        [".....kkkkkk.....", "...kkwwwwwwkk...", "..kwwwwwwwwwwk..", ".kwwppwwwwppwwk.", ".kwpppwwwwpppwk.",
         ".kwwppwwwwppwwk.", "kwwwwwwwwwwwwwwk", "kwwwwwppppwwwwwk", "kgwwwwppppwwwwgk", ".kwwwwwwwwwwwwk.",
         ".kggwwwwwwwwggk.", ".kwgkwwgkwwgkwk.", ".kwk.kwk.kwk.kk.", "..k...k...k....."],
        [".....kkkkkk.....", "...kkwwwwwwkk...", "..kwwwwwwwwwwk..", ".kwwppwwwwppwwk.", ".kwpppwwwwpppwk.",
         ".kwwppwwwwppwwk.", "kwwwwwwwwwwwwwwk", "kwwwwwwppwwwwwwk", "kgwwwwwppwwwwwgk", ".kwwwwwwwwwwwwk.",
         ".kggwwwwwwwwggk.", ".kwkgwwkgwwkgwk.", ".kk.kwk.kwk.kwk.", ".....k...k...k.."]),
}


def criar_bicho(tema, quadro):
    cores = BICHOS[tema][0]
    pixels = {(x, y): cores[c] for y, linha in enumerate(BICHOS[tema][quadro]) for x, c in enumerate(linha) if c in cores}
    img = pygame.Surface((16, 14), pygame.SRCALPHA)
    for pos, cor in pixels.items():
        img.set_at(pos, cor)
    return pygame.transform.scale(img, (48, 42))


# inimigos voadores: vespa, peixe-morcego, morcego de fogo e morcego (mesmo formato, cor por estágio)
ASAS = [["kk............kk", "kwwk........kwwk", "kwwwk......kwwwk", ".kwwwk.kk.kwwwk.", "..kwwkkcckkwwk..",
         "...kkcccccckk...", "....cyccccyc....", "....cccccccc....", ".....cwccwc.....", "......cccc......"],
        ["................", "................", "......k..k......", ".....kcckkck....", "....cccccccc....",
         "..kkcyccccyckk..", ".kwwcccccccckwk.", "kwwwkcwccwckwwwk", "kwwk..cccc..kwwk", "kk............kk"]]
CORES_VOADOR = [(245, 190, 30), (40, 150, 170), (230, 80, 30), (120, 70, 160)]


def criar_voador(tema, quadro):
    cores = {"k": (35, 20, 35), "c": CORES_VOADOR[tema], "w": (230, 225, 245), "y": (255, 40, 40)}
    img = pygame.Surface((16, 10), pygame.SRCALPHA)
    for y, linha in enumerate(ASAS[quadro]):
        for x, c in enumerate(linha):
            if c in cores:
                img.set_at((x, y), cores[c])
    return pygame.transform.scale(img, (48, 30))


class JogoCompleto(Jogo):
    cursor, chefe, tema = 0, None, 0

    def __init__(self):
        super().__init__()
        self.item_dif = self.nivel()
        FASES[:] = [gerar_fase(n, self.nivel()) for n in range(40)]

    def novo_jogo(self):
        fase = getattr(self, "fase", 0)
        super().novo_jogo()
        self.vidas = self.vidas_max()
        self.fase = fase
        self.carregar_fase()

    def carregar_fase(self):
        super().carregar_fase()
        self.tema = self.fase // 10
        self.terra, self.grama = bloco_tema(self.tema, False), bloco_tema(self.tema, True)
        if self.tema == 0:
            self.terra, self.grama = criar_bloco(False), criar_bloco(True)
            self.escorpioes = [criar_escorpiao(p) for p in PATAS]
        else:
            self.escorpioes = [criar_bicho(self.tema, q) for q in (1, 2)]

    def renascer(self):
        super().renascer()
        self.chefe = None
        self.voadores, self.caindo, self.relogio_voo = [], [], 0
        if self.fase < 39:
            self.sortear_bichos()
        if self.fase == 39:
            self.chefe = {"r": pygame.Rect(600, 10 * T - 80, 90, 80), "v": -2, "vida": 6, "inv": 0, "relogio": 0, "tiros": []}
            self.chegada.x = -1000  # o espaguete só aparece depois da vitória

    def sortear_bichos(self):
        """Espalha bichos extras em lugares aleatórios, longe do começo e do fim."""
        f = FASES[self.fase]
        perigo = {x for ini, n in f["buracos"] for x in range(ini, ini + n)} | set(f["espinhos"])
        livres = [x for x in range(14, f["largura"] - 7) if not perigo & set(range(x - 2, x + 4))]
        random.shuffle(livres)
        ocupados = [r.x // T for r, _ in self.inimigos]
        nivel = self.nivel()
        extras = (self.fase // 8, 3 + self.fase // 3, 6 + self.fase // 2)[nivel]
        for x in livres:
            if extras and all(abs(x - o) >= 4 for o in ocupados):
                self.inimigos.append([pygame.Rect(x * T, 10 * T - 40, 48, 40), random.choice((-2, 2))])
                ocupados.append(x)
                extras -= 1
        if nivel == 2:  # no difícil todos os bichos do chão são mais rápidos
            for inimigo in self.inimigos:
                inimigo[1] = 3 if inimigo[1] > 0 else -3
        colunas = range(15, f["largura"] - 7, 6)
        quantos = min((self.fase // 10, 2 + self.fase // 3, 5 + self.fase // 2)[nivel], len(colunas))
        self.voadores = [pygame.Rect(x * T, random.randint(290, 320), 40, 26)
                         for x in random.sample(colunas, quantos)]

    def desenhar_fundo(self, cam, tema=None):
        tema = self.tema if tema is None else tema
        if tema == 0:
            return super().desenhar_fundo(cam)
        t, agora = self.tela, pygame.time.get_ticks()
        _, cima, baixo, _, capa, morro, _ = TEMAS[tema]
        for i in range(24):
            t.fill([a + (b - a) * i // 23 for a, b in zip(cima, baixo)], (0, i * 20, LARGURA, 20))
        for i in range(-1, 8):
            x = i * 180 - int(cam * 0.3) % 180
            if tema == 3:  # torres com janelas acesas
                pygame.draw.rect(t, morro, (x, 170, 90, 320))
                for d in (0, 35, 70):
                    pygame.draw.rect(t, morro, (x + d, 145, 20, 30))
                pygame.draw.rect(t, (255, 190, 60), (x + 35, 220, 18, 30))
            else:
                pygame.draw.circle(t, morro, (x, 470), 130)
        if tema == 3:
            pygame.draw.circle(t, (230, 230, 200), (LARGURA - 110, 85), 40)
        for i in range(30):  # bolhas, brasas ou morcegos
            x = (i * 137 - int(cam * 0.2)) % LARGURA
            y = ALTURA - (agora // (12 + i % 7 * 3) + i * 91) % ALTURA
            if tema == 1:
                pygame.draw.circle(t, (190, 230, 255), (x, y), 3 + i % 4, 1)
            elif tema == 2:
                t.fill((255, 190, 60), (x, y, 4, 4))
            elif i < 7:
                y = 60 + i * 30 + (agora // 90 + i) % 5 * 4
                asa = 6 if (agora // 120 + i) % 2 else -4
                pygame.draw.lines(t, (0, 0, 0), False, [(x - 12, y - asa), (x, y), (x + 12, y - asa)], 4)
        if tema < 3:  # água ou lava no fundo dos buracos
            for x in range(0, LARGURA, 8):
                y = 450 + int(math.sin(x / 30 + agora / 250) * 6)
                t.fill((40, 140, 220) if tema == 1 else (255, 120, 20), (x, y, 8, ALTURA - y))

    # ----- mapa de fases -----
    def liberada(self):
        return self.cfg.get(self.chave_progresso(), 0)

    def escolher(self):
        if self.opcao == 0:
            self.estado, self.item_dif = "dificuldade", self.nivel()
        else:
            super().escolher()

    def chave_progresso(self):
        return ("liberada_facil", "liberada", "liberada_dificil")[self.nivel()]

    def aplicar_dificuldade(self, nivel):
        self.cfg["dificuldade"] = nivel
        FASES[:] = [gerar_fase(n, nivel) for n in range(40)]
        self.salvar_config()

    def cartao_dificuldade(self, i):
        return pygame.Rect(LARGURA // 2 - 230, 108 + i * 100, 460, 78)

    def evento_dificuldade(self, ev, tecla):
        escolhido = None
        if tecla in (pygame.K_UP, pygame.K_DOWN):
            self.item_dif = (self.item_dif + (1 if tecla == pygame.K_DOWN else -1)) % 3
            self.tocar("clique")
        elif tecla in (pygame.K_RETURN, pygame.K_SPACE):
            escolhido = self.item_dif
        elif tecla in (pygame.K_ESCAPE, pygame.K_m):
            self.estado = "menu"
        elif ev.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
            for i in range(3):
                if self.cartao_dificuldade(i).collidepoint(ev.pos):
                    self.item_dif = i
                    if ev.type == pygame.MOUSEBUTTONDOWN:
                        escolhido = i
        if escolhido is not None:
            self.tocar("clique")
            self.aplicar_dificuldade(escolhido)
            self.estado, self.cursor = "mapa", min(self.liberada(), 39)

    def desenhar_dificuldade(self):
        self.desenhar_fundo(pygame.time.get_ticks() // 15, 0)
        self.texto("DIFICULDADE", self.fonte_grande, 30)
        opcoes = [("FÁCIL", "5 vidas, poucos bichos", (70, 180, 90)),
                  ("NORMAL", "3 vidas, cada fase aperta mais", (230, 160, 40)),
                  ("DIFÍCIL", "2 vidas. DIFÍCIL MESMO.", (200, 45, 55))]
        for i, (nome, frase, cor) in enumerate(opcoes):
            r = self.cartao_dificuldade(i)
            if i == self.item_dif:
                r = r.inflate(30, 8)
                for x in (r.left - 26, r.right + 26):
                    moeda = self.moeda_quadros[(pygame.time.get_ticks() // 130) % 6]
                    self.tela.blit(moeda, moeda.get_rect(center=(x, r.centery)))
            self.cartao(r, cor, 16)
            self.texto(nome, self.fonte_grande, r.y + 6)
            self.texto(frase, self.fonte, r.bottom - 26)
        self.texto("Enter escolhe | Esc volta", self.fonte, 440)

    def casa(self, n):
        if n // 10 != self.cursor // 10:  # só o estágio aberto aparece
            return pygame.Rect(-100, -100, 1, 1)
        i = n % 10
        coluna, y = (i, 225) if i < 5 else (9 - i, 345)  # caminho em forma de U
        return pygame.Rect(127 + coluna * 150 - 32, y, 64, 54)

    def aba(self, e):
        return pygame.Rect(37 + e * 198, 60, 186, 44)

    def desenhar_mapa(self):
        t, agora = self.tela, pygame.time.get_ticks()
        e = self.cursor // 10
        self.desenhar_fundo(agora // 20, e)
        self.texto("ESCOLHA A FASE", self.fonte_grande, 10)
        for i, nome in enumerate(("CAMPOS", "ÁGUA", "LAVA", "CASTELO")):
            r = self.aba(i).move(0, -5 if i == e else 0)
            pygame.draw.rect(t, TEMAS[i][4] if i * 10 <= self.liberada() else (90, 85, 105), r, border_radius=10)
            pygame.draw.rect(t, (255, 220, 60) if i == e else (35, 25, 50), r, 4, border_radius=10)
            self.texto(nome, self.fonte, r.y + 12, r.x + 93 - self.fonte.size(nome)[0])

        base = e * 10
        for n in range(base, base + 9):  # trilha pontilhada entre as fases
            a, b = self.casa(n).center, self.casa(n + 1).center
            for p in range(1, 8):
                ponto = (a[0] + (b[0] - a[0]) * p // 8, a[1] + (b[1] - a[1]) * p // 8)
                pygame.draw.circle(t, (255, 255, 255) if n < self.liberada() else (110, 105, 125), ponto, 5)
        for n in range(base, base + 10):
            aberta, marcada = n <= self.liberada(), n == self.cursor
            r = self.casa(n)
            if marcada:
                r = r.inflate(12 + int(math.sin(agora / 150) * 5), 10)
            pygame.draw.rect(t, (35, 25, 50), r.move(0, 7), border_radius=14)
            cor = (200, 40, 55) if n == 39 else (255, 190, 40) if n < self.liberada() else TEMAS[e][4]
            pygame.draw.rect(t, cor if aberta else (90, 85, 105), r, border_radius=14)
            pygame.draw.rect(t, (255, 255, 255) if marcada else (35, 25, 50), r, 4, border_radius=14)
            if aberta:
                rotulo = "!!" if n == 39 else str(n % 10 + 1)
                self.texto(rotulo, self.fonte, r.centery - 10, r.centerx - self.fonte.size(rotulo)[0])
            else:  # cadeado
                pygame.draw.circle(t, (200, 200, 215), (r.centerx, r.centery - 6), 10, 4)
                pygame.draw.rect(t, (230, 190, 70), (r.centerx - 14, r.centery - 5, 28, 20))
            if n < self.liberada():  # fase já vencida ganha o espaguete
                mini = pygame.transform.scale(self.prato, (30, 17))
                t.blit(mini, mini.get_rect(center=(r.right - 6, r.top)))

        # o personagem anda até a fase escolhida
        alvo = self.casa(self.cursor)
        x, y = getattr(self, "boneco", (alvo.centerx, alvo.top))
        dx, dy = alvo.centerx - x, alvo.top - y
        andando = abs(dx) + abs(dy) > 4
        self.boneco = (x + dx * 0.18, y + dy * 0.18)
        q = self.quadros[4 + agora // 80 % 4] if andando else self.quadros[agora // 400 % 2]
        q = pygame.transform.flip(q, dx < -4, False)
        t.blit(q, q.get_rect(midbottom=(int(x), int(y) + 2)))

        nome = "CHEFÃO: ALMÔNDEGA" if self.cursor == 39 else f"FASE {nome_fase(self.cursor)}"
        if self.cursor > self.liberada():
            nome += " - BLOQUEADA"
        self.caixa_hud(227, 414, 400, 34)
        self.texto(nome, self.fonte, 420)
        self.texto("Cima/baixo: estágio | Enter: jogar | Esc: voltar", self.fonte, 455)

    def jogar_fase(self, n):
        if n <= self.liberada():
            self.fase, self.estado, self.tempo, self.do_menu = n, "transicao", 0, True
            self.tocar("clique")

    # ----- controles das telas novas -----
    def traduzir(self, ev):
        ev = super().traduzir(ev)
        nada = pygame.event.Event(pygame.USEREVENT)
        tecla = ev.key if ev.type == pygame.KEYDOWN else None
        if self.estado == "vitoria" and self.venceu and tecla == pygame.K_r:
            self.estado = "mapa"
            return nada
        if self.estado == "cutscene" and ev.type != pygame.QUIT:
            if tecla in (pygame.K_RETURN, pygame.K_SPACE, self.cfg["k_pular"]):
                self.estado, self.buffer = "jogando", 0
            return nada
        if self.estado == "dificuldade" and ev.type != pygame.QUIT:
            self.evento_dificuldade(ev, tecla)
            return nada
        if self.estado != "mapa" or ev.type == pygame.QUIT:
            return ev
        passos = {pygame.K_LEFT: -1, pygame.K_RIGHT: 1, pygame.K_UP: -10, pygame.K_DOWN: 10}
        if tecla in passos:
            self.cursor = (self.cursor + passos[tecla]) % 40
        elif tecla in (pygame.K_RETURN, pygame.K_SPACE):
            self.jogar_fase(self.cursor)
        elif tecla == pygame.K_ESCAPE:
            self.estado, self.item_dif = "dificuldade", self.nivel()
        elif tecla == pygame.K_m:
            self.estado = "menu"
        elif ev.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
            if ev.type == pygame.MOUSEBUTTONDOWN:
                for e in range(4):
                    if self.aba(e).collidepoint(ev.pos):
                        self.cursor = e * 10
                        return nada
            for n in range(40):
                if self.casa(n).collidepoint(ev.pos):
                    self.cursor = n
                    if ev.type == pygame.MOUSEBUTTONDOWN:
                        self.jogar_fase(n)
        return nada

    # ----- progresso, cutscenes e música -----
    def animar(self):
        if self.estado == "comendo" and self.tempo == 1:
            self.cfg[self.chave_progresso()] = max(self.liberada(), min(self.fase + 1, 39))
            self.salvar_config()
        antes = self.fase
        super().animar()
        if self.fase != antes and self.fase % 10 == 0:
            self.estado, self.tempo = "cutscene", 0

    def atualizar_musica(self):
        if self.estado == "cutscene":
            self.tempo += 1
            if self.tempo > 420:
                self.estado, self.buffer = "jogando", 0
        if not self.canal:
            return
        if self.estado in ("menu", "mapa", "dificuldade"):
            faixa = "menu"
        elif self.estado == "opcoes":
            faixa = "opcoes"
        elif self.estado in ("morto", "fim"):
            faixa = "morte"
        elif self.estado in ("comendo", "vitoria", "cutscene"):
            faixa = "espaguete"
        else:
            faixa = f"fase{self.fase // 10 % 2}"
        if faixa != self.faixa:
            self.faixa = faixa
            self.canal.play(self.musicas[faixa], loops=-1, fade_ms=300)
        self.canal.set_volume(self.cfg["musica"] / 10)

    def desenhar_cutscene(self):
        t, n = self.tela, self.tempo
        chegou = n >= 210
        tema = self.tema if chegou else self.tema - 1
        self.desenhar_fundo(n * 2, tema)
        chao = bloco_tema(tema, True)
        for x in range(0, LARGURA, T):
            t.blit(chao, (x, 400))
            t.blit(chao, (x, 440))
        quadro = self.quadros[4 + n // 5 % 4]
        if not chegou:  # corre até o portal e é sugado
            x, escala = min(n * 4, 650), max(1 - max(n - 165, 0) / 45, 0.05)
            for i in range(5):
                raio = 75 - i * 14 + n % 12
                pygame.draw.circle(t, TEMAS[self.tema][4] if i % 2 else (255, 255, 255), (680, 340), raio, 7)
            giro = pygame.transform.rotozoom(quadro, max(n - 165, 0) * 20, 2 * escala)
            t.blit(giro, giro.get_rect(center=(x, 342)))
            self.texto("Delícia! Mas o que é aquilo?", self.fonte, 60)
        else:  # cai no novo estágio
            y = min(-60 + (n - 210) ** 2 // 6, 400)
            img = pygame.transform.scale(self.quadros[3 if y < 400 else 0], (88, 116))
            t.blit(img, img.get_rect(midbottom=(LARGURA // 2, y)))
            self.texto(f"ESTÁGIO {self.tema + 1}", self.fonte_grande, 50)
            self.texto(TEMAS[self.tema][0], self.fonte_grande, 105)
            self.texto(TEMAS[self.tema][6], self.fonte, 170)
        self.texto("Enter pula", self.fonte, 450, LARGURA - 180)

    def desenhar(self):
        if self.estado == "mapa" or (self.estado == "transicao" and self.do_menu and self.tempo < 40):
            self.desenhar_mapa()
        elif self.estado == "cutscene":
            self.desenhar_cutscene()
        elif self.estado == "dificuldade":
            self.desenhar_dificuldade()
        else:
            return super().desenhar()
        self.desenhar_cortina()
        self.mostrar()

    # ----- chefão -----
    def posicao_voador(self, i, base):
        t = self.relogio_voo / 45 + base.x * 0.013  # cada bicho tem o seu próprio ritmo
        return pygame.Rect(int(base.x + math.sin(t / 1.7) * 100), int(base.y + math.sin(t * 1.6) * 40), 40, 26)

    def atualizar_voadores(self):
        self.relogio_voo += 1
        j = self.jogador
        for c in self.caindo:
            c[2] += 0.7
            c[1] += c[2]
        self.caindo = [c for c in self.caindo if c[1] < ALTURA + 40]
        for i, base in enumerate(self.voadores[:]):
            r = self.posicao_voador(i, base)
            if j.colliderect(r):
                if (self.vy > 0 or self.pisao) and j.bottom - r.top < 30:
                    self.caindo.append([r.centerx, r.centery, -8.0])
                    self.voadores.remove(base)
                    self.vy, self.barrigada, self.pisao = -10, False, 8
                    self.pontos += 80
                    self.tocar("pisar")
                    continue  # confere os outros voadores também
                self.morrer()
                return

    def desenhar_vencidos(self, cam):
        super().desenhar_vencidos(cam)
        agora = pygame.time.get_ticks()
        asas = [criar_voador(self.tema, q) for q in (0, 1)]
        for i, base in enumerate(self.voadores):
            r = self.posicao_voador(i, base)
            img = asas[(agora // 120) % 2]
            self.tela.blit(img, img.get_rect(center=(r.centerx - cam, r.centery)))
        for x, y, vy in self.caindo:
            img = pygame.transform.rotate(asas[0], vy * 25)
            self.tela.blit(img, img.get_rect(center=(x - cam, int(y))))

    def atualizar(self):
        super().atualizar()
        if self.estado == "jogando":
            self.atualizar_voadores()
        c, j = self.chefe, self.jogador
        if not c or self.estado != "jogando":
            return
        r = c["r"]
        c["inv"] = max(c["inv"] - 1, 0)
        c["relogio"] += 1
        r.x += c["v"]
        if r.left < 40 or r.right > self.largura - 40:
            c["v"] = -c["v"]
            r.x += c["v"]
        if c["relogio"] >= 55 + c["vida"] * 10 + (30, 0, -22)[self.nivel()]:  # atira macarrão na direção do jogador
            c["relogio"] = 0
            dx, dy = j.centerx - r.centerx, j.centery - r.centery
            d = max(math.hypot(dx, dy), 1)
            c["tiros"].append([r.centerx, r.centery, 5 * dx / d, 5 * dy / d])
        for tiro in c["tiros"][:]:
            tiro[0] += tiro[2]
            tiro[1] += tiro[3]
            if j.colliderect(pygame.Rect(int(tiro[0]) - 10, int(tiro[1]) - 8, 20, 16)):
                return self.morrer()
            if not (-20 < tiro[0] < self.largura + 20 and -20 < tiro[1] < 420):
                c["tiros"].remove(tiro)
        if j.colliderect(r):
            if self.vy > 0 and j.bottom - r.top < 35:
                self.vy, self.barrigada = -13, False
                if not c["inv"]:
                    c["vida"] -= 1
                    c["inv"], self.baque = 60, 12
                    c["v"] = c["v"] + (1 if c["v"] > 0 else -1) * (c["vida"] % 2)
                    self.pontos += 200
                    self.tocar("pisar")
                if c["vida"] <= 0:
                    self.chefe = None
                    self.chegada.x = 11 * T
            elif not c["inv"]:
                self.morrer()

    def desenhar_chefe(self, c, cam):
        if not hasattr(self, "bolas"):
            self.bolas = {(b, p): imagem_pixel(pixels_almondega(b, p), 32, 96)
                          for b in (False, True) for p in (False, True)}
            self.macarrao = imagem_pixel(pixels_macarrao(), 12, 36)
        t, agora, r = self.tela, pygame.time.get_ticks(), c["r"]
        x = r.centerx - cam
        boca = c["relogio"] > 35 + c["vida"] * 10 or c["relogio"] < 10  # abre antes e depois de atirar
        respira = math.sin(agora / 180) * 0.05
        if c["inv"] > 45:  # amassa quando leva pisada
            respira = -(c["inv"] - 45) / 40
        img = pygame.transform.scale(self.bolas[boca, agora % 2600 < 130],
                                     (int(96 * (1 - respira)), int(96 * (1 + respira))))
        img = pygame.transform.rotate(img, math.sin(agora / 230) * 6)  # gingado
        pulinho = abs(math.sin(agora / 230)) * 7
        largura = 70 - int(pulinho * 2)
        pygame.draw.ellipse(t, (20, 15, 30), (x - largura // 2, r.bottom - 6, largura, 10))
        if c["inv"] % 8 < 4:
            t.blit(img, img.get_rect(midbottom=(x, r.bottom + 2 - pulinho)))
        for i, (tx, ty, _, _) in enumerate(c["tiros"]):
            giro = pygame.transform.rotate(self.macarrao, -(agora * 0.45 + i * 90) % 360)
            t.blit(giro, giro.get_rect(center=(int(tx) - cam, int(ty))))

    def desenhar_hud(self):
        t, c = self.tela, self.chefe
        cam = max(0, min(self.jogador.centerx - LARGURA // 2, self.largura - LARGURA))
        if c:
            self.desenhar_chefe(c, cam)
        super().desenhar_hud()
        self.cartao((LARGURA // 2 - 70, 12, 140, 34), (222, 60, 70), 14)
        self.texto(f"FASE {nome_fase(self.fase)}", self.fonte, 19)
        if c:
            self.texto("ALMÔNDEGA", self.fonte, 52)
            for i in range(6):
                t.fill((230, 50, 40) if i < c["vida"] else (60, 50, 70), (LARGURA // 2 - 96 + i * 32, 78, 28, 14))


# ===== Tomates dourados: junte os 3 da fase e ganhe uma vida =====
TOMATE = [
    ".......kk.......", "......kvgk......", "...kk.kggk.kk...", "..kggkkggkkggk..",
    "...kvggggggggk..", "..kkkkvggvkkkk..", ".kyyyyggkgyyyyk.", "kyywwyykyyyyyyok",
    "kywwyyyyyyyyyyok", "kywyyyyyyyyyyyok", "kyyykkyyyykkyook", "kyyykkyyyykkyook",
    "kypyyyykkyyyypok", ".kyyyyyyyyyyook.", "..kkooooooookk..", "....kkkkkkkk....",
]
MAX_VIDAS = 9


class JogoTomates(JogoCompleto):
    def carregar_fase(self):
        super().carregar_fase()
        self.vidas_inicio, self.aviso_vida = self.vidas, 0
        self.tomates, self.tomates_pegos = [], 0
        if self.fase == 39:  # sem tomates na luta contra o chefão
            return
        f = FASES[self.fase]
        buracos = {x for ini, n in f["buracos"] for x in range(ini, ini + n)}
        for parte in (1, 2, 3):
            x = f["largura"] * parte // 4
            while x in buracos or x in f["espinhos"]:
                x += 1
            self.tomates.append(pygame.Rect(x * T + 8, 248, 24, 24))

    def atualizar(self):
        super().atualizar()
        self.aviso_vida = max(self.aviso_vida - 1, 0)
        if self.estado != "jogando":
            return
        for tomate in self.tomates[:]:
            if self.jogador.colliderect(tomate):
                self.tomates.remove(tomate)
                self.tomates_pegos += 1
                self.pontos += 100
                self.tocar("moeda")
                if self.tomates_pegos == 3:
                    self.vidas = min(self.vidas + 1, MAX_VIDAS)
                    self.aviso_vida = 120
                    self.tocar("vitoria")

    def escolher_pausa(self):
        # reiniciar a fase não pode servir para ganhar a mesma vida várias vezes
        limite = self.vidas_inicio if self.item_pausa == 2 else MAX_VIDAS
        vidas = min(self.vidas, limite)
        super().escolher_pausa()
        self.vidas = vidas

    def imagem_tomate(self):
        if not hasattr(self, "arte_tomate"):
            cores = {"k": (100, 45, 0), "y": (255, 206, 45), "o": (230, 140, 15), "w": (255, 252, 215),
                     "g": (55, 165, 65), "v": (130, 220, 90), "p": (255, 130, 80)}
            pixels = {(x, y): cores[c] for y, l in enumerate(TOMATE) for x, c in enumerate(l) if c in cores}
            self.arte_tomate = imagem_pixel(pixels, 16, 32)
        return self.arte_tomate

    def brilho_tomate(self, x, y, agora):
        """Halo pulsante, raios girando e faíscas em volta do tomate."""
        luz = pygame.Surface((100, 100), pygame.SRCALPHA)
        pulso = math.sin(agora / 300)
        for i in range(8):
            ang = agora / 1400 + i * math.tau / 8
            pontas = [(50 + math.cos(ang + d) * 46, 50 + math.sin(ang + d) * 46) for d in (-0.14, 0.14)]
            pygame.draw.polygon(luz, (255, 240, 140, 55), [(50, 50), *pontas])
        for raio, alfa in ((32, 35), (26, 55), (20, 80)):
            pygame.draw.circle(luz, (255, 225, 90, alfa), (50, 50), int(raio + pulso * 3))
        self.tela.blit(luz, (x - 50, y - 50))
        for i in range(3):
            ang = -agora / 600 + i * math.tau / 3
            sx, sy = x + math.cos(ang) * 29, y + math.sin(ang) * 22
            tam = 2 + 3 * abs(math.sin(agora / 250 + i * 2))
            pygame.draw.line(self.tela, (255, 255, 230), (sx - tam, sy), (sx + tam, sy), 2)
            pygame.draw.line(self.tela, (255, 255, 230), (sx, sy - tam), (sx, sy + tam), 2)

    def desenhar_vencidos(self, cam):
        super().desenhar_vencidos(cam)
        img, agora = self.imagem_tomate(), pygame.time.get_ticks()
        for tomate in self.tomates:
            x = tomate.centerx - cam
            if not -60 < x < LARGURA + 60:
                continue
            y = tomate.centery + math.sin(agora / 420 + tomate.x) * 7  # sobe e desce devagar
            self.brilho_tomate(x, y, agora)
            girando = pygame.transform.rotate(img, math.sin(agora / 650 + tomate.x) * 10)
            self.tela.blit(girando, girando.get_rect(center=(x, round(y))))

    def desenhar_hud(self):
        super().desenhar_hud()
        if self.fase == 39:
            return
        self.cartao((16, 130, 112, 36), (62, 42, 96), 18)
        img = self.imagem_tomate()
        for i in range(3):
            if i < self.tomates_pegos:
                self.tela.blit(img, (27 + i * 32, 132))
            else:
                pygame.draw.circle(self.tela, (30, 20, 46), (43 + i * 32, 149), 9)
        if self.aviso_vida:
            self.texto("+1 VIDA!", self.fonte_grande, 90 + self.aviso_vida // 6)


# ===== Poderes: pimenta, queijo e manjericão =====
PODERES = {  # nome, cor do brilho, duração em quadros (0 = até levar um golpe)
    "pimenta": ("PIMENTA TURBO!", (255, 90, 40), 480),
    "queijo": ("ESCUDO DE QUEIJO!", (255, 220, 70), 0),
    "manjericao": ("PULO DUPLO DE MANJERICÃO!", (90, 220, 90), 720),
}
ARTE_PODER = {
    "pimenta": [".......gg.", "......gg..", ".....kggk.", "....krrrk.", "...krwrrk.", "..krwrrk..",
                ".krrrrk...", "krrrrk....", "krrkk.....", ".kk......."],
    "queijo": ["..........", "......kk..", "....kkyyk.", "..kkyyyyk.", "kkyyyyyyyk", "kyyooyyyyk",
               "kyyooyyoyk", "kyyyyyyyyk", "kyoyyyyyyk", "kkkkkkkkkk"],
    "manjericao": [".....kk...", "....kggk..", "...kgwggk.", "..kgwgvgk.", ".kggggvgk.", ".kgggvggk.",
                   ".kggvgggk.", "..kgvggk..", "...vkkk...", "..vv......"],
}


class JogoPoderes(JogoTomates):
    pimenta = 0

    def renascer(self):
        super().renascer()
        self.pimenta = self.asas = self.protegido = self.aviso_poder = 0
        self.escudo, self.salto_extra, self.nome_poder = False, False, ""

    def carregar_fase(self):
        super().carregar_fase()
        f = FASES[self.fase]
        perigo = {x for ini, n in f["buracos"] for x in range(ini, ini + n)} | set(f["espinhos"])
        tipos = list(PODERES)
        if self.fase == 39:
            self.poderes = [(pygame.Rect(4 * T, 230, 32, 32), "queijo")]
            return
        quantos = max(1, f["largura"] // 90)  # poucos e bem longe uns dos outros
        self.poderes = []
        for i in range(quantos):
            x = f["largura"] * (2 * i + 1) // (2 * quantos) + 5  # +5 para não grudar nos tomates
            while x in perigo:
                x += 1
            self.poderes.append((pygame.Rect(x * T + 4, 340, 32, 32), tipos[(self.fase + i) % 3]))

    def morrer(self):
        caiu = self.jogador.bottom > 430  # buraco não tem escudo que salve
        if not caiu:
            if self.pimenta or self.protegido:
                return
            if self.escudo:
                self.escudo, self.protegido = False, 90
                self.tocar("pisar")
                return
        super().morrer()

    def atualizar(self):
        j = self.jogador
        for nome in ("pimenta", "asas", "protegido", "aviso_poder"):
            setattr(self, nome, max(getattr(self, nome) - 1, 0))
        if self.no_chao:
            self.salto_extra = True
        elif self.asas and self.buffer and not self.coyote and self.salto_extra:
            self.vy, self.buffer, self.salto_extra, self.barrigada = PULO * 0.9, 0, False, False
            self.tocar("pulo")
        if self.pimenta:  # encostou, o bicho voa
            area = j.inflate(16, 4)
            for inimigo in self.inimigos[:]:
                if area.colliderect(inimigo[0]):
                    self.derrotar(inimigo)
                    self.pontos += 50
                    self.tocar("pisar")
            for i, base in reversed(list(enumerate(self.voadores))):
                r = self.posicao_voador(i, base)
                if area.colliderect(r):
                    self.caindo.append([r.centerx, r.centery, -8.0])
                    self.voadores.remove(base)
                    self.pontos += 80
        super().atualizar()
        if self.estado != "jogando":
            return
        for item in self.poderes[:]:
            rect, tipo = item
            if self.jogador.colliderect(rect):
                self.poderes.remove(item)
                self.nome_poder, _, duracao = PODERES[tipo]
                self.aviso_poder = 120
                self.tocar("vitoria")
                if tipo == "pimenta":
                    self.pimenta = duracao
                elif tipo == "queijo":
                    self.escudo = True
                else:
                    self.asas = duracao

    def icone_poder(self, tipo):
        if not hasattr(self, "icones"):
            cores = {"k": (50, 25, 20), "r": (230, 45, 35), "g": (60, 180, 70), "v": (40, 120, 50),
                     "w": (255, 255, 230), "y": (255, 215, 70), "o": (215, 150, 30)}
            self.icones = {nome: imagem_pixel({(x, y): cores[c] for y, l in enumerate(a)
                                               for x, c in enumerate(l) if c in cores}, 10, 30)
                           for nome, a in ARTE_PODER.items()}
        return self.icones[tipo]

    def desenhar_vencidos(self, cam):
        super().desenhar_vencidos(cam)
        t, agora, j = self.tela, pygame.time.get_ticks(), self.jogador
        for rect, tipo in self.poderes:
            x, y = rect.centerx - cam, rect.centery + round(math.sin(agora / 300 + rect.x) * 6)
            raio = 24 + int(math.sin(agora / 180) * 3)
            pygame.draw.circle(t, PODERES[tipo][1], (x, y), raio, 3)
            pygame.draw.circle(t, (255, 255, 255), (x, y), raio - 5, 1)
            img = self.icone_poder(tipo)
            t.blit(img, img.get_rect(center=(x, y)))
        if self.estado != "jogando":
            return
        x, y = j.centerx - cam, j.centery
        if self.pimenta:  # rastro de fogo
            for i in range(8):
                fase = (agora // 30 + i * 9) % 40
                lado = 1 if self.esquerda else -1
                cor = (255, 220, 60) if fase < 14 else (255, 120, 30) if fase < 28 else (220, 50, 30)
                t.fill(cor, (x + lado * (8 + fase), y + (i * 13) % 44 - 20 - fase // 5, 7, 7))
        if self.escudo or self.protegido % 10 > 4:
            pygame.draw.circle(t, (255, 225, 80), (x, y), 38 + int(math.sin(agora / 150) * 2), 4)
        if self.asas:  # folhas girando em volta
            for i in range(3):
                ang = agora / 250 + i * math.tau / 3
                pygame.draw.ellipse(t, (90, 220, 90), (x + math.cos(ang) * 32 - 7, y + math.sin(ang) * 14 - 4, 14, 8))

    def desenhar_hud(self):
        super().desenhar_hud()
        ativos = [("pimenta", self.pimenta), ("queijo", int(self.escudo)), ("manjericao", self.asas)]
        linha = 0
        for tipo, resta in ativos:
            if not resta:
                continue
            y = 176 + linha * 46
            self.cartao((16, y, 112, 38), (62, 42, 96), 18)
            self.tela.blit(self.icone_poder(tipo), (26, y + 3))
            total = PODERES[tipo][2]
            largura = 56 * resta // total if total else 56
            self.tela.fill(PODERES[tipo][1], (62, y + 15, largura, 9))
            linha += 1
        if self.aviso_poder:
            self.texto(self.nome_poder, self.fonte_grande if len(self.nome_poder) < 20 else self.fonte, 120)


# ===== Animações dos poderes =====
ROSTOS = {"pimenta": ((4, 5), (6, 3), (5, 6)), "queijo": ((4, 5), (7, 5), (5, 7)),
          "manjericao": ((3, 4), (6, 4), (4, 6))}  # olho, olho, boca


class JogoEfeitos(JogoPoderes):
    def renascer(self):
        super().renascer()
        self.explosoes = []

    def atualizar(self):
        antes = {tipo for _, tipo in self.poderes}
        total = len(self.poderes)
        super().atualizar()
        for explosao in self.explosoes:
            explosao[1] += 1
        self.explosoes = [e for e in self.explosoes if e[1] < 55]
        if len(self.poderes) < total and self.aviso_poder == 120:
            tipo = next(k for k, v in PODERES.items() if v[0] == self.nome_poder)
            self.explosoes.append([tipo, 0])
            self.baque = 8

    def icone_poder(self, tipo):
        if not hasattr(self, "fofos"):
            self.fofos = {}
        if tipo not in self.fofos:
            img = super().icone_poder(tipo).copy()
            olho1, olho2, boca = ROSTOS[tipo]
            for x, y in (olho1, olho2):
                img.fill((45, 20, 20), (x * 3, y * 3, 3, 5))
                img.fill((255, 255, 255), (x * 3, y * 3, 2, 2))
                img.fill((255, 130, 150), (x * 3 + (-3 if (x, y) == olho1 else 3), y * 3 + 5, 4, 2))
            img.fill((45, 20, 20), (boca[0] * 3, boca[1] * 3, 5, 2))
            self.fofos[tipo] = img
        return self.fofos[tipo]

    def estrelinha(self, x, y, tam, cor):
        pontos = [(x + math.cos(i * math.pi / 4) * (tam if i % 2 == 0 else tam / 3),
                   y + math.sin(i * math.pi / 4) * (tam if i % 2 == 0 else tam / 3)) for i in range(8)]
        pygame.draw.polygon(self.tela, cor, pontos)

    def particula(self, tipo, x, y, tam, giro):
        t = self.tela
        if tipo == "pimenta":  # bolinhas de fogo
            pygame.draw.circle(t, (230, 60, 30), (x, y), tam)
            pygame.draw.circle(t, (255, 215, 70), (x, y), tam // 2)
        elif tipo == "queijo":  # cubinhos de queijo com furo
            pygame.draw.rect(t, (255, 215, 70), (x - tam, y - tam, tam * 2, tam * 2), border_radius=3)
            pygame.draw.circle(t, (215, 150, 30), (x + tam // 3, y), max(tam // 3, 1))
        else:  # folhinhas
            dx, dy = math.cos(giro) * tam * 1.6, math.sin(giro) * tam * 1.6
            pontos = [(x + dx, y + dy), (x - dy / 2, y + dx / 2), (x - dx, y - dy), (x + dy / 2, y - dx / 2)]
            pygame.draw.polygon(t, (90, 205, 85), pontos)
            pygame.draw.line(t, (35, 120, 50), (x - dx, y - dy), (x + dx, y + dy), 2)

    def desenhar_vencidos(self, cam):
        JogoTomates.desenhar_vencidos(self, cam)
        t, agora, j = self.tela, pygame.time.get_ticks(), self.jogador
        for rect, tipo in self.poderes:  # pula como gelatina esperando ser pego
            x = rect.centerx - cam
            if not -60 < x < LARGURA + 60:
                continue
            onda = math.sin(agora / 240 + rect.x)
            y = rect.centery - round(abs(onda) * 12)
            aperto = (1 - abs(onda)) ** 4 * 0.22
            luz = pygame.Surface((80, 80), pygame.SRCALPHA)
            for raio, alfa in ((36, 40), (28, 70), (21, 110)):
                pygame.draw.circle(luz, (*PODERES[tipo][1], alfa), (40, 40), raio + int(onda * 3))
            t.blit(luz, (x - 40, y - 40))
            img = pygame.transform.scale(self.icone_poder(tipo), (int(36 * (1 + aperto)), int(36 * (1 - aperto))))
            t.blit(img, img.get_rect(center=(x, y)))
            for i in range(4):
                ang = agora / 500 + i * math.tau / 4
                self.estrelinha(x + math.cos(ang) * 31, y + math.sin(ang) * 31,
                                3 + 4 * abs(math.sin(agora / 200 + i)), (255, 255, 235))
        if self.estado != "jogando":
            return
        x, y = j.centerx - cam, j.centery
        lado = 1 if self.esquerda else -1
        if self.pimenta:
            for i in range(12):
                idade = (agora // 22 + i * 7) % 42
                self.particula("pimenta", x + lado * (10 + idade * 1.4),
                               y + 16 - (i * 11) % 34 - idade * 0.4, max(9 - idade // 5, 2), 0)
        if self.escudo or self.protegido % 10 > 4:
            bolha = pygame.Surface((100, 100), pygame.SRCALPHA)
            raio = 41 + int(math.sin(agora / 170) * 3)
            pygame.draw.circle(bolha, (255, 225, 90, 60), (50, 50), raio)
            pygame.draw.circle(bolha, (255, 235, 130, 230), (50, 50), raio, 3)
            pygame.draw.arc(bolha, (255, 255, 255, 230), (20, 20, 60, 60), 1.8, 2.9, 5)
            t.blit(bolha, (x - 50, y - 50))
            for i in range(3):
                ang = agora / 420 + i * math.tau / 3
                self.particula("queijo", x + math.cos(ang) * raio, y + math.sin(ang) * raio, 5, 0)
        if self.asas:  # asinhas de folha batendo
            bate = math.sin(agora / (70 if not self.no_chao else 160))
            for s in (-1, 1):
                for k in range(3):
                    self.particula("manjericao", x + s * (26 + k * 9), y - 6 - bate * (6 + k * 5) + k * 4,
                                   9 - k * 2, (0 if s > 0 else math.pi) - s * bate * 0.6)
        for tipo, idade in self.explosoes:  # estouro na hora de pegar
            cor = PODERES[tipo][1]
            for atraso in (0, 8):
                raio = (idade - atraso) * 6
                if 0 < raio < 150:
                    pygame.draw.circle(t, cor if atraso else (255, 255, 255), (x, y), raio, max(9 - raio // 18, 1))
            for i in range(14):
                ang = i * math.tau / 14
                longe = 105 * (1 - (1 - idade / 55) ** 3)
                self.particula(tipo, x + math.cos(ang) * longe, y + math.sin(ang) * longe + idade * idade / 60,
                               max(int(8 * (1 - idade / 55)), 2), ang + idade / 5)
            if idade < 45:  # o ícone sobe quicando, todo feliz
                cresce = 1 + math.sin(min(idade, 18) / 18 * math.pi) * 0.8
                tam = int(36 * cresce)
                img = pygame.transform.scale(self.icone_poder(tipo), (tam, tam))
                img = pygame.transform.rotate(img, math.sin(idade / 4) * 14)
                t.blit(img, img.get_rect(center=(x, y - 70 - min(idade, 20))))
                for s in (-1, 1):
                    self.estrelinha(x + s * 40, y - 80 - idade // 2, 9, (255, 240, 120))


# ===== Animação de quando o personagem fica parado =====
class JogoParado(JogoEfeitos):
    ocioso = 0

    def renascer(self):
        super().renascer()
        self.ocioso = 0

    def atualizar(self):
        antes = self.jogador.topleft
        super().atualizar()
        parado = self.jogador.topleft == antes and self.no_chao and not (self.agachado or self.deitado)
        self.ocioso = self.ocioso + 1 if parado else 0

    def desenhar(self):
        if self.estado != "jogando" or not self.ocioso:
            return super().desenhar()
        original = self.rosto_hud = self.quadros[0]
        self.quadros[0] = self.quadro_parado(original)
        try:
            super().desenhar()
        finally:
            self.quadros[0], self.rosto_hud = original, None

    def quadro_parado(self, base):
        n, w, h = self.ocioso, base.get_width(), base.get_height()
        dormindo = n > 600
        img = base.copy()
        if dormindo or n % 170 > 160:  # olhos fechados
            for x in (18, 26):
                img.fill((255, 176, 134), (x, 18, 4, 4))
                img.fill((45, 20, 25), (x, 20, 4, 2))
        if n > 240:  # bochechas rosadas
            for x in (14, 32):
                img.fill((255, 120, 140), (x, 26, 4, 2))
        # respiração: o corpo sobe e desce sem tirar os pés do chão
        folego = round((math.sin(n / (30 if dormindo else 16)) + 1) * (2 if dormindo else 1.2))
        if dormindo:
            return self.quadro_dormindo(img, n - 600)
        tela = pygame.Surface((w, h), pygame.SRCALPHA)
        tela.blit(pygame.transform.scale(img, (w, h - folego)), (0, folego))
        return tela

    def quadro_dormindo(self, img, n):
        """Veste a touca no desenho e deita o conjunto: assim ela nunca sai da cabeça."""
        w, h = img.get_width(), img.get_height()
        corpo = pygame.Surface((w, h + 16), pygame.SRCALPHA)
        corpo.blit(img, (0, 16))
        touca = [(6, 26), (10, 11), (24, 3), (39, 9), (33, 14), (38, 26)]
        pygame.draw.polygon(corpo, (110, 140, 235), touca)
        pygame.draw.polygon(corpo, (50, 35, 80), touca, 2)
        pygame.draw.rect(corpo, (255, 250, 253), (5, 22, 34, 8), border_radius=4)
        pygame.draw.circle(corpo, (255, 250, 253), (38, 11), 5)
        deitando = min(n / 40, 1)  # vai deitando aos poucos
        deitado = pygame.transform.rotate(corpo, 90 * deitando)
        if deitando < 1:
            return deitado
        folego = round((math.sin(n / 30) + 1) * 1.5)
        largura, altura = deitado.get_width(), deitado.get_height()
        return pygame.transform.scale(deitado, (largura, altura - folego))

    def desenhar_vencidos(self, cam):
        super().desenhar_vencidos(cam)
        n, j, t = self.ocioso, self.jogador, self.tela
        if self.estado != "jogando" or n <= 240:
            return
        x, topo, escuro = j.centerx - cam, j.bottom - 60, (60, 35, 70)
        if n > 600:
            self.desenhar_soninho(x, topo, n - 600)
            return
        abre = min((n - 240) / 18, 1)
        abre = 1 + 2.7 * (abre - 1) ** 3 + 1.7 * (abre - 1) ** 2  # o balão "pula" ao aparecer
        flutua = round(math.sin(n / 18) * 3)
        cx, cy = x + 54, topo - 50 + flutua
        partes = [(-28, 4, 20), (-12, -14, 22), (14, -15, 23), (30, 3, 21), (12, 15, 21), (-13, 15, 21), (0, 0, 28)]
        bolinhas = [(x + 14 - cx, topo - 2 - cy, 4), (x + 22 - cx, topo - 16 - cy, 7)]
        for extra, cor in ((3, escuro), (0, (255, 250, 253))):  # contorno e depois o recheio
            for dx, dy, r in bolinhas + partes:
                pygame.draw.circle(t, cor, (cx + int(dx * abre), cy + int(dy * abre)), max(int(r * abre), 1) + extra)
        if abre < 0.9:
            return
        prato = pygame.transform.scale(self.prato, (56, 32))
        t.blit(prato, prato.get_rect(center=(cx, cy + 9)))
        for i in range(3):  # fumacinha quentinha
            base = cx - 14 + i * 14
            pontos = [(base + math.sin(n / 9 + p / 2 + i) * 3, cy - 8 - p * 3) for p in range(7)]
            pygame.draw.lines(t, (190, 175, 215), False, pontos, 3)
        for i in range(2):  # coraçõezinhos subindo
            fase = (n + i * 45) % 90
            self.desenhar_coracao(int(cx + 34 + math.sin(fase / 10) * 6) - i * 80, cy - 18 - fase // 3, True, 2)

    def desenhar_soninho(self, x, topo, n):
        if n < 40:  # ainda está deitando
            return
        t, chao = self.tela, topo + 60
        lado = -1 if self.esquerda else 1
        raio = 3 + int((math.sin(n / 30) + 1) * 3.5)  # bolhinha no nariz
        bolha = (x + lado * (6 + raio // 2), chao - 34 - raio)
        pygame.draw.circle(t, (190, 230, 255), bolha, raio)
        pygame.draw.circle(t, (90, 150, 215), bolha, raio, 2)
        pygame.draw.circle(t, (255, 255, 255), (bolha[0] - raio // 3, bolha[1] - raio // 3), max(raio // 4, 1))
        for i in range(3):  # Zzz coloridos saindo da cabeça
            fase = ((n + i * 32) % 96) / 96
            zx = x - lado * (8 + fase * 30) + math.sin(fase * 9) * 5
            zy, tam = chao - 52 - fase * 58, 5 + int(fase * 8)
            pontos = [(zx, zy), (zx + tam, zy), (zx, zy + tam), (zx + tam, zy + tam)]
            pygame.draw.lines(t, (60, 35, 70), False, pontos, 7)
            pygame.draw.lines(t, ((255, 170, 205), (170, 215, 255), (255, 230, 130))[i], False, pontos, 3)
        for dx, dy, atraso in ((-50, -48, 0), (44, -62, 2), (26, -96, 4)):  # estrelas piscando
            self.estrelinha(x + dx, chao + dy, 3 + 4 * abs(math.sin(n / 25 + atraso)), (255, 245, 160))


if __name__ == "__main__":
    JogoParado().rodar()
