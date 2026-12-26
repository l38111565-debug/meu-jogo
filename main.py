"""Versão Android: carrega plataforma.py e acrescenta controles de toque."""
import os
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
    def __init__(self):
        super().__init__()
        pygame.key.get_pressed = self.teclas
        self.fonte_toque = pygame.font.Font(None, 40)
        # desenhos prontos no formato da tela são copiados bem mais rápido
        self.ceu, self.terra, self.grama = self.ceu.convert(), self.terra.convert(), self.grama.convert()
        self.nuvem = self.nuvem.convert_alpha()
        self.imagens_botoes = {(n, a): self.criar_botao(n, a) for n in BOTOES for a in (70, 150)}
        self.textos = {}
        self.prazo, self.pulados = pygame.time.get_ticks(), 0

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
        # celular lento: pula alguns desenhos para o jogo não ficar em câmera lenta
        agora = pygame.time.get_ticks()
        self.prazo += 1000 / 60
        if agora > self.prazo + 8 and self.pulados < 2:
            self.pulados += 1
            return
        self.pulados = 0
        if agora - self.prazo > 100:
            self.prazo = agora
        super().desenhar()

    def mostrar(self):
        for nome in visiveis(self.estado):
            (cx, cy), r, _ = BOTOES[nome]
            alfa = 150 if nome in dedos.values() else 70
            self.tela.blit(self.imagens_botoes[nome, alfa], (cx - r, cy - r))
        super().mostrar()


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
