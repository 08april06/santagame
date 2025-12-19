# chapter3_rudolph.py 

import pygame as pg
import random
import os
import sys
from fail import run_fail_screen   #실패 화면 불러오기
pg.mixer.pre_init(44100, -16, 2, 512)
pg.mixer.init()

SFX_CLICK = pg.mixer.Sound("assets/pop.mp3")
SFX_CLICK.set_volume(0.6)

WIDTH, HEIGHT = 800, 600
FPS = 60

GROUND_Y = HEIGHT - 120
ITEM_MIN_SPEED = 200
ITEM_MAX_SPEED = 260
GAME_TIME = 70
MAX_LIFE = 3

WHITE = (255, 255, 255)
REQUIRED_FOOD = 0   #음식 최소 30개 필요


# ===== 이미지 자동으로다가 넣어버리긔 =====
def load_and_scale(path, max_w=120):
    img = pg.image.load(path).convert_alpha()
    w, h = img.get_width(), img.get_height()
    if w > max_w:
        scale = max_w / w
        img = pg.transform.scale(img, (int(w * scale), int(h * scale)))
    return img


class Item:
    def __init__(self, x, img, type_name):
        self.x = x
        self.y = -50
        self.img = img
        self.type = type_name
        self.speed = random.randint(ITEM_MIN_SPEED, ITEM_MAX_SPEED)

    def update(self, dt):
        self.y += self.speed * dt

    def draw(self, screen):
        screen.blit(self.img, (self.x, self.y))

    def rect(self):
        return pg.Rect(self.x, self.y, self.img.get_width(), self.img.get_height())


def run():
    pg.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("Chapter 3 – Rudolph Survival Game")
    clock = pg.time.Clock()

    base = os.path.dirname(os.path.abspath(__file__))
    assets = os.path.join(base, "assets")
    draw = os.path.join(assets, "draw")

    # ===== 이미지 =====
    bg = pg.image.load(os.path.join(draw, "chap3.png")).convert()
    bg = pg.transform.scale(bg, (WIDTH, HEIGHT))

    rudolph = load_and_scale(os.path.join(draw, "rudolph.png"), max_w=120)
    img_food = load_and_scale(os.path.join(draw, "chap3food.png"), max_w=90)
    img_trash1 = load_and_scale(os.path.join(draw, "chap3trash1.png"), max_w=90)
    img_trash2 = load_and_scale(os.path.join(draw, "chap3trash2.png"), max_w=90)

    r_x = WIDTH // 2
    r_y = GROUND_Y + 10
    r_speed = 350

    life = MAX_LIFE
    items = []
    food_count = 0   #먹은 음식 개수!! 완전 프로 먹방러 루돌프!!
    start_ticks = pg.time.get_ticks()

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        now = (pg.time.get_ticks() - start_ticks) / 1000.0
        time_left = GAME_TIME - now

        # ===== 제한시간 종료 =====
        if time_left <= 0:
            # 음식 30개 미만이면 실패
            if food_count < REQUIRED_FOOD:
                return "fail"
            return "success"

        for event in pg.event.get():
            if event.type == pg.QUIT:
                return "quit"

        # ===== 루돌프 이동 =====
        keys = pg.key.get_pressed()
        if keys[pg.K_LEFT]:
            r_x -= r_speed * dt
        if keys[pg.K_RIGHT]:
            r_x += r_speed * dt

        r_x = max(0, min(WIDTH - rudolph.get_width(), r_x))

        # ===== 아이템 두두등장 =====
        if random.random() < 0.02:
            kind = random.choice(["food", "trash1", "trash2"])
            img = img_food if kind == "food" else img_trash1 if kind == "trash1" else img_trash2

            max_x = max(0, WIDTH - img.get_width())
            items.append(Item(random.randint(0, max_x), img, kind))

        # ===== 충돌사고 충돌 충돌!!!!! =====
        r_rect = pg.Rect(r_x, r_y, rudolph.get_width(), rudolph.get_height())

        for obj in items[:]:
            obj.update(dt)

            if r_rect.colliderect(obj.rect()):
                if obj.type in ["trash1", "trash2"]:
                    life -= 1
                    if life <= 0:
                        return "fail"
                else:
                    # 음식: count 증가
                    food_count += 1

                items.remove(obj)
                continue

            if obj.y > HEIGHT:
                items.remove(obj)

        # ===== 렌더스 =====
        screen.blit(bg, (0, 0))
        screen.blit(rudolph, (r_x, r_y))

        for obj in items:
            obj.draw(screen)

        # HUD
        font = pg.font.SysFont("malgungothic", 26)
        hud = font.render(
            f"Life: {life}   Time: {int(time_left)}   Food: {food_count}/{REQUIRED_FOOD}",
            True, WHITE
        )
        screen.blit(hud, (10, 10))

        pg.display.flip()

    return "success"



#이제 여기서 여부를 가립니다 느핰
def main():
    result = run()

    # === 실패 ===
    if result == "fail":
        run_fail_screen(stage=3)
        return

    # === ESC 종료 ===
    if result == "quit":
        pg.quit()
        sys.exit()

    # === 성공 → story4.py 실행 ===
    if result == "success":
        story_path = os.path.join(os.path.dirname(__file__), "story4.py")
        os.execl(sys.executable, sys.executable, story_path)


if __name__ == "__main__":
    main()
