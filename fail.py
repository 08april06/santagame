# fail.py
import pygame as pg
import sys
import os
pg.mixer.pre_init(44100, -16, 2, 512)
pg.mixer.init()

SFX_CLICK = pg.mixer.Sound("assets/pop.mp3")
SFX_CLICK.set_volume(0.6)

WIDTH, HEIGHT = 800, 600


def load_img(name):
    return pg.image.load(os.path.join("assets", "fail", name)).convert_alpha()


def run_fail_screen(stage):  
    """
    stage = 1,2,3,4 중 하나.
    어떤 게임에서 실패했는지 알려주는 값.
    """
    pg.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("게임 실패")

    clock = pg.time.Clock()

    # 배경 이미지
    bg = pg.image.load("assets/htimages/fail_back.webp")
    bg = pg.transform.scale(bg, (WIDTH, HEIGHT))

    wood = pg.image.load("assets/htimages/wood.png")
    wood = pg.transform.scale(wood, (700, 170))

    #높이 조절 설정
    WOOD_Y = 300           # 나무판 Y 위치
    TEXT_Y = 400 # 실패 문구 Y 위치
    BUTTON_Y = TEXT_Y + 80 # 버튼 두 개 Y 위치
    # =============================

    # 버튼 클랴스
    class Btn:
        def __init__(self, x, y, text, callback):
            self.rect = pg.Rect(x, y, 260, 55)
            self.text = text
            self.callback = callback

        def draw(self, surf):
            mouse = pg.mouse.get_pos()
            hover = self.rect.collidepoint(mouse)
            color = (255, 255, 255) if hover else (235, 235, 235)
            pg.draw.rect(surf, color, self.rect, border_radius=10)

            font = pg.font.SysFont("malgungothic", 26, True)
            txt = font.render(self.text, True, (0, 0, 0))
            surf.blit(txt, txt.get_rect(center=self.rect.center))

        def handle(self, event):
            if event.type == pg.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
                self.callback()

    # 아아 이거슨 자료구조의 콜.백.함.수 이므니라.

    def restart():
        """각 게임 회차별로 다시 시작"""
        pg.display.quit()
        pg.quit()

        if stage == 1:
            next_file = "main_scene.py"
        elif stage == 2:
            next_file = "main_scene.py"
        elif stage == 3:
            next_file = "main_scene.py"
        else:
            # ] 게임 4는 무조건 4만 다시 하기!!!!
            next_file = "chapter4_delivery.py"

        path = os.path.join(os.path.dirname(__file__), next_file)
        os.execl(sys.executable, sys.executable, path)
        sys.exit()

    def quit_game():
        pg.quit()
        sys.exit()

    # 버튼 생성 (Y값 자동 반영)
    restart_btn = Btn(WIDTH // 2 - 260 - 10, BUTTON_Y, "다시하기", restart)
    quit_btn    = Btn(WIDTH // 2 + 10, BUTTON_Y, "게임종료", quit_game)

    # 메ㅔ인
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                quit_game()

            restart_btn.handle(event)
            quit_btn.handle(event)

        screen.blit(bg, (0, 0))

        # 나무판
        screen.blit(wood, (WIDTH // 2 - 350, WOOD_Y))

        # 실패 문구
        font = pg.font.SysFont("malgungothic", 34, True)
        text = font.render("너무 못해서 쫓겨났어요!", True, (0, 0, 0))
        screen.blit(text, text.get_rect(center=(WIDTH // 2, TEXT_Y)))

        # 버튼 출력
        restart_btn.draw(screen)
        quit_btn.draw(screen)

        pg.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    run_fail_screen(stage=1)
