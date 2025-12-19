import pygame as pg
import sys
import os
import subprocess   #opening.py
pg.mixer.pre_init(44100, -16, 2, 512)
pg.mixer.init()

SFX_CLICK = pg.mixer.Sound("assets/pop.mp3")
SFX_CLICK.set_volume(0.6)


# 기본 설정
WIDTH, HEIGHT = 800, 600
ASSET = "assets/htimages"

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("산타 게임 - 메인")

clock = pg.time.Clock()

# 리소스 가직ㅇ고 오기
def load(img):
    return pg.image.load(os.path.join(ASSET, img)).convert_alpha()

bg_main = load("main.webp")
wood_img = load("wood.png")

# 문쟈 설정
def draw_text(surface, text, size, x, y, color, bold=False, center=False, rotate=0, shadow=False):
    font = pg.font.SysFont("malgungothic", size, bold)
    txt = font.render(text, True, color)

    # 그림좌.
    if shadow:
        shadow_txt = font.render(text, True, (0, 0, 0))
        if center:
            rect = shadow_txt.get_rect(center=(x+4, y+4))
        else:
            rect = shadow_txt.get_rect(topleft=(x+4, y+4))
        rotated_shadow = pg.transform.rotate(shadow_txt, rotate)
        surface.blit(rotated_shadow, rect)

    # 메인 문좌.
    rotated = pg.transform.rotate(txt, rotate)
    if center:
        rect = rotated.get_rect(center=(x, y))
    else:
        rect = rotated.get_rect(topleft=(x, y))
    surface.blit(rotated, rect)


#벝흔.
class WoodButton:
    def __init__(self, x, y, w, h, text, onclick):
        self.x, self.y = x, y
        self.w, self.h = w, h
        self.text = text
        self.onclick = onclick
        self.rect = pg.Rect(x - w//2, y - h//2, w, h)

    def draw(self, surface):
        mouse = pg.mouse.get_pos()
        hovered = self.rect.collidepoint(mouse)

        scale = 1.05 if hovered else 1.0
        img = pg.transform.smoothscale(
            wood_img,
            (int(self.w * scale), int(self.h * scale))
        )

        img_rect = img.get_rect(center=(self.x, self.y))
        surface.blit(img, img_rect)

        draw_text(surface, self.text, 30, self.x, self.y + 10,
                  (0, 0, 0), bold=True, center=True)

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            self.onclick()


# 버튼 두둠침ㄴ 둠칑
def go_story():
    print("▶ 오프닝 있는 전체 시나리오 시작")
    subprocess.Popen([sys.executable, "opening.py"])   #opening.py 드가자

def go_no_story():
    print("▶ 오프닝 없이 바로 게임 시작")
    subprocess.Popen([sys.executable, "story1.py"])  # 게임1 바로 드가자


# 버튼 생성 상성 상생스!!!
btn1 = WoodButton(WIDTH//2 - 180, HEIGHT - 120, 400, 200, "게임 시작", go_story)
btn2 = WoodButton(WIDTH//2 + 180, HEIGHT - 120, 400, 200, "오프닝 없는 시작", go_no_story)


# 메인 로지ㄱ
def main_scene():
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            btn1.handle_event(event)
            btn2.handle_event(event)

        # 뱌경
        screen.blit(pg.transform.smoothscale(bg_main, (WIDTH, HEIGHT)), (0, 0))

        # subtitle (기울기 유지)
        draw_text(screen,
                  "연말에 한가한 사람들을 위한!!",
                  28, 40, 35,
                  (255, 255, 255),
                  bold=True,
                  center=False,
                  rotate=-10,
                  shadow=True)

        # title
        draw_text(screen,
                  "산타 게임",
                  85, WIDTH // 2, 150,
                  (255, 255, 255),
                  bold=True,
                  center=True,
                  shadow=True)

        # 버튼
        btn1.draw(screen)
        btn2.draw(screen)

        pg.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main_scene()
