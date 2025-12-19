# chapter2_packing.py

import pygame as pg
import random
import os
import math
import sys
from fail import run_fail_screen   # 실패 화면 연결
pg.mixer.pre_init(44100, -16, 2, 512)
pg.mixer.init()

SFX_CLICK = pg.mixer.Sound("assets/pop.mp3")
SFX_CLICK.set_volume(0.6)

WIDTH, HEIGHT = 800, 600
FPS = 60

ASSET_DIR = "assets/draw"

# 선물 순서 고정
GIFT_ORDER = [0, 1, 2, 3, 4]

# 단계별 개수 (최소, 최대)
GIFT_DIFFICULTY = {
    0: (3, 3),
    1: (4, 4),
    2: (5, 5),
    3: (6, 6),
    4: (6, 7),
}

SEQUENCE_SPEED = [0.8, 0.8, 0.6, 0.5, 0.4]

STEP_KEYS = {0: pg.K_LEFT, 1: pg.K_UP, 2: pg.K_RIGHT}
ARROW_TEXT = {0: "←", 1: "↑", 2: "→"}


class PackagingArrowStage:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pg.time.Clock()

        # 폰트
        self.font_big = pg.font.SysFont("malgungothic", 40, bold=True)
        self.font_text = pg.font.SysFont("malgungothic", 28)

        # 선물 포장 이미지
        self.step_imgs = [
            self.load_image("box1.png", (220,150,150)),
            self.load_image("box2.png", (150,220,150)),
            self.load_image("giftbox.png", (150,150,220)),
        ]

        # 이미지
        self.gifts = [
            self.load_image("gift1.png", (240,190,190)),
            self.load_image("gift2.png", (190,240,190)),
            self.load_image("gift3.png", (190,190,240)),
            self.load_image("gift4.png", (230,230,170)),
            self.load_image("gift5.png", (170,230,230)),
        ]

        self.bg = self.load_image("chap2.png", (20,25,30))
        self.bg = pg.transform.smoothscale(self.bg, (WIDTH, HEIGHT))

        self.center_y = HEIGHT//2 - 80
        self.conveyor_y = 395

    # 이미지 불러오기
    def load_image(self, name, fallback):
        path = os.path.join(ASSET_DIR, name)
        if os.path.isfile(path):
            try:
                return pg.image.load(path).convert_alpha()
            except:
                pass
        surf = pg.Surface((200,200), pg.SRCALPHA)
        surf.fill(fallback)
        return surf

    # 시퀸스 보여주기
    def show_sequence(self, seq, speed, gift):
        gift_scaled = pg.transform.smoothscale(gift, (120,120))
        for s in seq:
            elapsed = 0
            while elapsed < speed:
                dt = self.clock.tick(FPS)/1000
                elapsed += dt
                t = min(1, elapsed/speed)

                self.screen.blit(self.bg, (0,0))

                blink = 1 + math.sin(t*math.pi)*0.15
                g = pg.transform.smoothscale(gift_scaled,
                      (int(120*blink), int(120*blink)))

                self.screen.blit(g, g.get_rect(center=(WIDTH//2, self.center_y-40)))

                size = int(100*blink)
                font_dyn = pg.font.SysFont("malgungothic", size, bold=True)
                arr = font_dyn.render(ARROW_TEXT[s], True, (255,255,255))
                self.screen.blit(arr, arr.get_rect(center=(WIDTH//2, self.center_y+30)))

                pg.display.flip()

    def input_sequence(self, seq, gift):
        idx = 0
        gift_scaled = pg.transform.smoothscale(gift, (120,120))

        while idx < len(seq):
            self.clock.tick(FPS)

            for e in pg.event.get():
                if e.type == pg.QUIT:
                    return None
                if e.type == pg.KEYDOWN:
                    if e.key == STEP_KEYS[seq[idx]]:
                        if idx == 0: step_kind = 0
                        elif idx == len(seq)-1: step_kind = 2
                        else: step_kind = 1

                        self.play_step_anim(step_kind)
                        idx += 1
                    else:
                        return False

            self.screen.blit(self.bg, (0,0))
            self.screen.blit(gift_scaled,
                gift_scaled.get_rect(center=(WIDTH//2,self.center_y-40)))

            t1 = self.font_big.render("입력하세요!", True,(255,255,200))
            self.screen.blit(t1, (WIDTH//2-t1.get_width()//2, 20))

            t2 = self.font_text.render(f"{idx}/{len(seq)}", True,(200,200,255))
            self.screen.blit(t2, (WIDTH//2-t2.get_width()//2, HEIGHT-80))

            pg.display.flip()

        return True

    def play_step_anim(self, step_kind):
        img = self.step_imgs[step_kind]
        small = pg.transform.smoothscale(img, (90,90))

        t = 0
        while t < 1:
            dt = self.clock.tick(FPS)/1000
            t += dt*4

            scale = 1 + math.sin(t*math.pi)*0.12
            frame = pg.transform.smoothscale(
                small, (int(90*scale), int(90*scale))
            )

            self.screen.blit(self.bg,(0,0))
            box_rect = frame.get_rect(center=(WIDTH//2, self.conveyor_y))
            self.screen.blit(frame, box_rect)

            pg.display.flip()

    def run_round(self, rid):
        gift_idx = GIFT_ORDER[rid]
        gift = self.gifts[gift_idx]

        length = random.randint(*GIFT_DIFFICULTY[gift_idx])
        seq = [random.randint(0,2) for _ in range(length)]

        self.show_sequence(seq, SEQUENCE_SPEED[rid], gift)
        return self.input_sequence(seq, gift)

    def run(self):
        for r in range(5):
            res = self.run_round(r)
            if res in (False, None):
                return res #판별하는ㅇ곳
        return True

def main():
    pg.init()
    screen = pg.display.set_mode((WIDTH,HEIGHT))
    pg.display.set_caption("Chapter 2")

    game = PackagingArrowStage(screen)
    res = game.run()

    # 실패 실패 실패 완전 대.실.ㅠㅐ
    if res is False:
        run_fail_screen(stage=2)
        return

    # ESC 종료
    if res is None:
        pg.quit()
        sys.exit()

    # 성 공 했 기
    if res is True:
        story_path = os.path.join(os.path.dirname(__file__), "story3.py")
        os.execl(sys.executable, sys.executable, story_path)


if __name__ == "__main__":
    main()
