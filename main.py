"""Versão Android: carrega plataforma.py e acrescenta controles de toque."""
import gc
import math
import os
import time
import traceback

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
    tempo_tela, media_desenho, media_tela = 0.0, 0.0, 0.0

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
        self.fonte_medidor = pygame.font.Font(None, 22)
        gc.freeze()  # menos pausas do coletor de memória

    def teclas(self):
        mapa = {"esquerda": self.cfg["k_esquerda"], "direita": self.cfg["k_direita"],
                "baixo": pygame.K_DOWN, "correr": self.cfg["k_correr"], "pular": self.cfg["k_pular"]}
        return Teclas(_teclas_reais(), {mapa[b] for b in dedos.values() if b in mapa})

    def aplicar_janela(self):
        pass  # no celular não existe janela para maximizar

    def botao_em(self, ev):
        x, y = ev.x * W, ev.y * H
        for nome in visiveis(self.estado):
            (cx, cy), r, _ = BOTOES[nome]
            if (x - cx) ** 2 + (y - cy) ** 2 <= (r + 14) ** 2:
                return nome
        return None

    def traduzir(self, ev):
        if ev.type == pygame.FINGERUP:
            dedos.pop(ev.finger_id, None)
        elif ev.type in (pygame.FINGERDOWN, pygame.FINGERMOTION):
            botao = self.botao_em(ev)
            novo = botao != dedos.get(ev.finger_id)
            dedos[ev.finger_id] = botao
            if novo and botao in ("pular", "pausa"):
                if botao == "pausa":
                    tecla = pygame.K_p
                elif self.estado == "jogando":
                    tecla = self.cfg["k_pular"]
                elif self.estado == "fim" or (self.estado == "vitoria" and self.venceu):
                    tecla = pygame.K_r
                else:
                    tecla = pygame.K_RETURN
                ev = pygame.event.Event(pygame.KEYDOWN, key=tecla)
        elif ev.type == pygame.KEYDOWN and ev.key == getattr(pygame, "K_AC_BACK", -1):
            ev = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
        return super().traduzir(ev)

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

    def desenhar(self):
        inicio = time.perf_counter()
        self.tempo_tela = 0.0
        super().desenhar()
        gasto = (time.perf_counter() - inicio) * 1000 - self.tempo_tela
        self.media_desenho += (gasto - self.media_desenho) * 0.05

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
        if tema in (1, 2):
            cor = (40, 140, 220) if tema == 1 else (255, 120, 20)
            for x in range(0, W, 16):
                y = 450 + int(math.sin(x / 30 + agora / 250) * 6)
                t.fill(cor, (x, y, 16, H - y))

    def mostrar(self):
        for nome in visiveis(self.estado):
            (cx, cy), r, _ = BOTOES[nome]
            alfa = 150 if nome in dedos.values() else 70
            self.tela.blit(self.imagens_botoes[nome, alfa], (cx - r, cy - r))
        if self.estado == "jogando":
            info = "desenho %d ms | tela %d ms" % (self.media_desenho, self.media_tela)
            self.tela.blit(self.fonte_medidor.render(info, False, (0, 0, 0)), (W // 2 - 90, H - 18))
        inicio = time.perf_counter()
        super().mostrar()
        self.tempo_tela = (time.perf_counter() - inicio) * 1000
        self.media_tela += (self.tempo_tela - self.media_tela) * 0.05


def mostrar_erro(texto):
    """Em vez de só fechar, escreve o erro na tela para dar para tirar um print."""
    print(texto)
    pygame.init()
    tela = _set_mode((W, H), pygame.SCALED | pygame.FULLSCREEN)
    fonte = pygame.font.Font(None, 20)
    linhas = [p[i:i + 100] for p in texto.splitlines() for i in range(0, len(p), 100)]
    tela.fill((0, 0, 0))
    for n, linha in enumerate(linhas[-26:]):
        tela.blit(fonte.render(linha, True, (255, 255, 255)), (10, 10 + n * 18))
    pygame.display.flip()
    while not any(e.type == pygame.QUIT for e in pygame.event.get()):
        pygame.time.wait(100)


if __name__ == "__main__":
    try:
        JogoAndroid().rodar()
    except Exception:
        mostrar_erro(traceback.format_exc())
