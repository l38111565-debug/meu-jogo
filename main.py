"""Versão Android: carrega plataforma.py e acrescenta controles de toque."""
import os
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


class JogoAndroid(base.JogoParado):
    def __init__(self):
        super().__init__()
        pygame.key.get_pressed = self.teclas
        self.fonte_toque = pygame.font.Font(None, 40)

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

    def mostrar(self):
        camada = pygame.Surface((W, H), pygame.SRCALPHA)
        for nome in visiveis(self.estado):
            centro, r, texto = BOTOES[nome]
            alfa = 150 if nome in dedos.values() else 70
            pygame.draw.circle(camada, (255, 255, 255, alfa), centro, r)
            pygame.draw.circle(camada, (35, 25, 50, 160), centro, r, 3)
            letra = self.fonte_toque.render(texto, True, (35, 25, 50))
            camada.blit(letra, letra.get_rect(center=centro))
        self.tela.blit(camada, (0, 0))
        super().mostrar()


if __name__ == "__main__":
    JogoAndroid().rodar()
