# story1.py

import pygame as pg
import sys
import os
import subprocess

pg.mixer.pre_init(44100, -16, 2, 512)
pg.mixer.init()

SFX_CLICK = pg.mixer.Sound("assets/pop.mp3")
SFX_CLICK.set_volume(0.6)

WIDTH, HEIGHT = 800, 600
ASSET = "assets/draw"
ASSET_HT = "assets/htimages"

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("산타 게임 - 챕터1 설명")

clock = pg.time.Clock()


def load(folder, name):
    return pg.image.load(os.path.join(folder, name)).convert_alpha()


bg = load(ASSET, "chap1.png")
bg = pg.transform.scale(bg, (WIDTH, HEIGHT))

wood = load(ASSET_HT, "wood.png")

font_big = pg.font.SysFont("malgungothic", 30, True)
font_rule = pg.font.SysFont("malgungothic", 28, True)


def draw_center(surface, text, y, font, color=(0, 0, 0)):
    rendered = font.render(text, True, color)
    rect = rendered.get_rect(center=(WIDTH // 2, y))
    surface.blit(rendered, rect)


# 글자 위치 높낮잉
CONFIG = {
    "scene1": {"rule_offset_y": 60},
    "scene2": {"start_offset_y": 50}
}

btn_next_rect = pg.Rect(WIDTH - 170, HEIGHT - 200, 140, 50)
wood_rect = pg.Rect(WIDTH // 2 - 350, HEIGHT - 220, 700, 180)

current_scene = 1


def story1_scene():
    global current_scene

    while True:

        # ------------------ 이벤트 이벤ㅌ으 ------------------
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            if event.type == pg.MOUSEBUTTONDOWN:
                mx, my = event.pos

                # Scene 1 → Scene 2
                if current_scene == 1 and btn_next_rect.collidepoint(mx, my):
                    SFX_CLICK.play()   # 달칵!
                    current_scene = 2
                    continue

                # Scene 2 → 게임 시작
                if current_scene == 2 and wood_rect.collidepoint(mx, my):
                    SFX_CLICK.play()   # 달칵슨!!
                    subprocess.Popen([sys.executable, "chapter1_making.py"])
                    pg.quit()
                    sys.exit()

        # ------------------ 화면 그리기 슥삭슥삭슨 ------------------
        screen.blit(bg, (0, 0))

        # ===== Scene 1 =====
        if current_scene == 1:
            wood_scaled = pg.transform.scale(wood, (700, 180))
            screen.blit(wood_scaled, (WIDTH // 2 - 350, HEIGHT - 220))

            offset = CONFIG["scene1"]["rule_offset_y"]
            draw_center(screen, "선물을 만들기 위해", HEIGHT - 195 + offset, font_rule)
            draw_center(screen, "떨어지는 소품들을 모으자!", HEIGHT - 155 + offset, font_rule)

            pg.draw.rect(screen, (255, 255, 255), btn_next_rect, border_radius=10)

            txt = font_big.render("다음 →", True, (0, 0, 0))
            txt_rect = txt.get_rect()
            txt_rect.centery = btn_next_rect.centery
            txt_rect.right = btn_next_rect.right - 15
            screen.blit(txt, txt_rect)

        # ===== Scene 2 =====
        elif current_scene == 2:
            wood_scaled = pg.transform.scale(wood, (700, 180))
            screen.blit(wood_scaled, (WIDTH // 2 - 350, HEIGHT - 220))

            offset = CONFIG["scene2"]["start_offset_y"]
            draw_center(screen, "start!", HEIGHT - 165 + offset, font_big)

        pg.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    story1_scene()
