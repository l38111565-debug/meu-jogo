"""Versão Android: carrega plataforma.py e acrescenta controles de toque."""
import gc
import math
import os

# o sensor de movimento não pode virar controle (precisa vir antes do pygame.init)
os.environ["SDL_ACCELEROMETER_AS_JOYSTICK"] = "0"

import pygame
import plataforma as base

W, H = base.LARGURA, base.ALTURA
if "ANDROID_PRIVATE" in os.environ:  # o progresso sobrevive a atualizações do app
    base.ARQUIVO_CONFIG = os.path.join(os.environ["ANDROID_PRIVATE"], "config.json")

# nome: (centro, raio, texto)
BOTOES = {
    "esquerda": ((70, H - 80), 46, "<"),
    "direita": ((180, H - 80), 46, ">"),
    "baixo": ((280, H - 50), 36, "v"),
    "correr": ((W - 180, H - 60), 40, "B"),
    "pular": ((W - 70, H - 100), 52, "A"),
    "pausa": ((W - 34, 120), 24, "II"),
}

dedos = {}  # id do dedo -> botão apertado
_teclas_reais = pygame.key.get_pressed


class Teclas:
    def __init__(self, reais, virtuais):
        self.reais, self.virtuais = reais, virtuais

    def __getitem__(self, tecla):
        return tecla in self.virtuais or self.reais[tecla]


def visiveis(estado):
    if estado == "jogando":
        return list(BOTOES)
    if estado in ("morto", "fim", "vitoria", "cutscene"):
        return ["pular"]
    return []  # menus, mapa e pausa: basta tocar na tela


# tela cheia: o jogo amplia até ocupar a altura toda, e não só 1x ou 2x
_set_mode = pygame.display.set_mode
pygame.display.set_mode = lambda tamanho, *a, **k: _set_mode(tamanho, pygame.SCALED | pygame.FULLSCREEN)
pygame.display.toggle_fullscreen = lambda: 0


class JogoAndroid(base.JogoParado):
    cenarios, antes, atraso = {}, 0, 0.0

    def __init__(self):
        super().__init__()
        pygame.key.get_pressed = self.teclas
        self.fonte_toque = pygame.font.Font(None, 40)
        # desenhos prontos no formato da tela são copiados bem mais rápido
        self.ceu, self.terra, self.grama = self.ceu.convert(), self.terra.convert(), self.grama.convert()
        self.nuvem = self.nuvem.convert_alpha()
        self.imagens_botoes = {(n, a): self.criar_botao(n, a) for n in BOTOES for a in (70, 150)}
        self.textos = {}
        self.cenarios = {}
        self.antes, self.atraso = pygame.time.get_ticks(), 0.0
        gc.freeze()  # menos pausas do coletor de memória

    def criar_botao(self, nome, alfa):
        _, r, texto = BOTOES[nome]
        img = pygame.Surface((2 * r, 2 * r), pygame.SRCALPHA)
        pygame.draw.circle(img, (255, 255, 255, alfa), (r, r), r)
        pygame.draw.circle(img, (35, 25, 50, 160), (r, r), r, 3)
        letra = self.fonte_toque.render(texto, True, (35, 25, 50))
        img.blit(letra, letra.get_rect(center=(r, r)))
        return img.convert_alpha()

    def texto(self, msg, fonte, y, x=None):
        escala = 3 if fonte is self.fonte_grande else 2
        chave = (msg, escala)
        if chave not in self.textos:
            if len(self.textos) > 200:
                self.textos.clear()
            imgs = [fonte.render(msg, False, c) for c in ((255, 255, 255), (35, 25, 50))]
            self.textos[chave] = [pygame.transform.scale(i, (i.get_width() * escala, i.get_height() * escala))
                                  for i in imgs]
        img, sombra = self.textos[chave]
        x = x if x is not None else (W - img.get_width()) // 2
        self.tela.blit(sombra, (x + escala, y + escala))
        self.tela.blit(img, (x, y))

    def atualizar(self):
        # a física anda no tempo real (até 3 passos por desenho), sem câmera lenta
        agora = pygame.time.get_ticks()
        self.atraso = min(self.atraso + agora - self.antes, 50.0)
        self.antes = agora
        while self.atraso >= 15:
            self.atraso -= 1000 / 60
            super().atualizar()
            if self.estado != "jogando":
                break

    def camada(self, topo, altura, espaco, desenho):
        """Desenha uma vez um cenário que se repete; depois é só copiar."""
        img = pygame.Surface((W + espaco, altura)).convert()
        img.fill((1, 2, 3))
        for x in range(0, W + 3 * espaco, espaco):
            desenho(img, x, -topo)
        img.set_colorkey((1, 2, 3), pygame.RLEACCEL)
        return img, topo, espaco

    def criar_cenario(self, tema):
        if tema == 0:
            ceu = self.ceu.copy()
            sx, sy = W - 110, 85
            for i in range(8):
                c, n = math.cos(i * math.tau / 8), math.sin(i * math.tau / 8)
                pygame.draw.line(ceu, (255, 224, 90), (sx + c * 48, sy + n * 48), (sx + c * 64, sy + n * 64), 6)
            pygame.draw.circle(ceu, (255, 224, 90), (sx, sy), 40)
            pygame.draw.circle(ceu, (255, 244, 160), (sx, sy), 30)
            camadas = []
            for fator, cor, raio, espaco in ((0.25, (140, 205, 150), 170, 290), (0.5, (105, 180, 110), 120, 230)):
                camadas.append((fator, self.camada(
                    H - 20 - raio, raio + 20, espaco,
                    lambda im, x, dy, cor=cor, raio=raio: pygame.draw.circle(im, cor, (x, H - 20 + dy), raio))))
            return ceu, camadas

        _, cima, baixo, _, _, morro, _ = base.TEMAS[tema]
        ceu = pygame.Surface((W, H)).convert()
        for i in range(24):
            ceu.fill([a + (b - a) * i // 23 for a, b in zip(cima, baixo)], (0, i * 20, W, 20))

        def enfeite(im, x, dy):
            if tema == 3:
                pygame.draw.rect(im, morro, (x, 170 + dy, 90, 320))
                for d in (0, 35, 70):
                    pygame.draw.rect(im, morro, (x + d, 145 + dy, 20, 30))
                pygame.draw.rect(im, (255, 190, 60), (x + 35, 220 + dy, 18, 30))
            else:
                pygame.draw.circle(im, morro, (x, 470 + dy), 130)

        if tema == 3:
            pygame.draw.circle(ceu, (230, 230, 200), (W - 110, 85), 40)
        topo = 145 if tema == 3 else 340
        return ceu, [(0.3, self.camada(topo, H - topo, 180, enfeite))]

    def desenhar_fundo(self, cam, tema=None):
        tema = self.tema if tema is None else tema
        if tema not in self.cenarios:
            self.cenarios[tema] = self.criar_cenario(tema)
        ceu, camadas = self.cenarios[tema]
        t, agora = self.tela, pygame.time.get_ticks()
        t.blit(ceu, (0, 0))
        if tema == 0:
            for x, y, vel, fator in ((0, 40, 20, 0.10), (330, 110, 12, 0.07), (620, 60, 28, 0.15), (900, 150, 16, 0.12)):
                t.blit(self.nuvem, (int((x + agora * vel / 1000 - cam * fator) % (W + 320) - 160), y))
        for fator, (img, topo, espaco) in camadas:
            t.blit(img, (-(int(cam * fator) % espaco), topo))
        if tema == 0:
            return
        for i in range(12):  # menos partículas que no computador
            x = (i * 137 - int(cam * 0.2)) % W
            y = H - (agora // (12 + i % 7 * 3) + i * 91) % H
            if tema == 1:
                pygame.draw.circle(t, (190, 230, 255), (x, y), 3 + i % 4, 1)
            elif tema == 2:
                t.fill((255, 190, 60), (x, y, 4, 4))
            elif i < 7:
                y = 60 + i * 30 + (agora // 90 + i) % 5 * 4
                asa = 6 if (agora // 120 + i) % 2 else -4
                pygame.draw.lines(t, (0, 0, 0), False, [(x - 12, y - asa), (x, y), (x + 12, y - asa)], 4)
        if tema < 3:
            cor = (40, 140, 220) if tema == 1 else (255, 120, 20)
            for x in range(0, W, 16):
                y = 450 + int(math.sin(x / 30 + agora / 250) * 6)
                t.fill(cor, (x, y, 16, H - y))

    def mostrar(self):
        for nome in visiveis(self.estado):
            (cx, cy), r, _ = BOTOES[nome]
            alfa = 150 if nome in dedos.values() else 70
            self.tela.blit(self.imagens_botoes[nome, alfa], (cx - r, cy - r))
        super().mostrar()


if __name__ == "__main__":
    JogoAndroid().rodar()
