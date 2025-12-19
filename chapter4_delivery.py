# chapter4_delivery.py

import pygame as pg
import random, math, os, sys
from dataclasses import dataclass
from fail import run_fail_screen   # 실패 화면
pg.mixer.pre_init(44100, -16, 2, 512)
pg.mixer.init()

SFX_CLICK = pg.mixer.Sound("assets/pop.mp3")
SFX_CLICK.set_volume(0.6)

WIDTH, HEIGHT = 960, 540
FPS = 60

TIME_LIMIT = 60.0
PENALTY_TIME = 2.5
HIT_COOLDOWN = 0.9

SCROLL_SPEED_BASE = 160
SCROLL_SPEED_GROWTH = 18

SPAWN_CLOUD_EVERY = 0.60
SPAWN_HOUSE_EVERY = 0.85
SPAWN_ACCEL_EVERY = 15.0
SPAWN_ACCEL_FACTOR = 0.86

PLAYER_SPEED = 300
PLAYER_MAX_WH = (130, 70)

CLOUD_SIZE = (70, 55)
HOUSE_SIZE = (46, 46)

ASSETS = "assets/draw"

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
clock = pg.time.Clock()
font = pg.font.SysFont("malgungothic", 22)


# -------------------- 우와 ㅇ와우 --------------------
def clamp(v, lo, hi):
    return max(lo, min(hi, v))

def scale_keep_aspect(img, max_wh):
    mw, mh = max_wh
    w, h = img.get_width(), img.get_height()
    s = min(mw / w, mh / h)
    return pg.transform.smoothscale(img, (int(w*s), int(h*s)))

def load(path, max_wh=None):
    img = pg.image.load(path).convert_alpha()
    if max_wh:
        img = scale_keep_aspect(img, max_wh)
    return img


# -------------------- 둥둥슨 하는 애들 모음집 --------------------
@dataclass
class Sled:
    x: float; y: float
    img: pg.Surface
    def rect(self):
        w,h = self.img.get_width(), self.img.get_height()
        return pg.Rect(int(self.x-w/2), int(self.y-h/2), w,h)

@dataclass
class Cloud:
    x: float; y: float; vx: float
    img: pg.Surface
    def rect(self):
        w,h = self.img.get_width(), self.img.get_height()
        return pg.Rect(int(self.x-w/2), int(self.y-h/2), w,h)

@dataclass
class House:
    x: float; y: float; vx: float
    img: pg.Surface
    def rect(self):
        w,h = self.img.get_width(), self.img.get_height()
        return pg.Rect(int(self.x-w/2), int(self.y-h/2), w,h)

def aabb(a,b):
    return a.colliderect(b)


# -------------------- 우리 아가들 경로.  --------------------
SPR_bg    = load(os.path.join(ASSETS, "chap4.png"))
SPR_santa = load(os.path.join(ASSETS, "chap4santa.png"), PLAYER_MAX_WH)
SPR_cloud = load(os.path.join(ASSETS, "chap4cloud.png"), CLOUD_SIZE)
SPR_home  = load(os.path.join(ASSETS, "chap4home1.png"), HOUSE_SIZE)


def draw_bg(scroll):
    bw = SPR_bg.get_width()
    x1 = -scroll % bw
    x2 = x1 - bw
    screen.blit(SPR_bg, (x1,0))
    screen.blit(SPR_bg, (x2,0))


# -------------------- 메.인. 두두두두두등장이오. --------------------
def main():

    player = Sled(WIDTH*0.25, HEIGHT*0.55, SPR_santa)

    clouds = []
    houses = []

    score = 0
    time_left = TIME_LIMIT
    total_t = 0
    hit_cool = 0

    cloud_t = 0
    house_t = 0
    accel_t = 0

    cloud_period = SPAWN_CLOUD_EVERY
    house_period = SPAWN_HOUSE_EVERY

    bg_scroll = 0
    running = True

    # -------------------------- 게임임 --------------------------
    while running:
        dt = clock.tick(FPS) / 1000

        for e in pg.event.get():
            if e.type == pg.QUIT:
                running = False

        keys = pg.key.get_pressed()
        if keys[pg.K_ESCAPE]:
            running = False

        # ------------------- 로직, -------------------
        if time_left > 0:

            dx = (keys[pg.K_RIGHT] or keys[pg.K_d]) - (keys[pg.K_LEFT] or keys[pg.K_a])
            dy = (keys[pg.K_DOWN]  or keys[pg.K_s]) - (keys[pg.K_UP]   or keys[pg.K_w])
            l = math.hypot(dx,dy) or 1

            player.x += (dx/l)*PLAYER_SPEED*dt
            player.y += (dy/l)*PLAYER_SPEED*dt

            pr = player.rect()
            player.x = clamp(player.x, pr.w/2, WIDTH-pr.w/2)
            player.y = clamp(player.y, pr.h/2, HEIGHT-pr.h/2)

            total_t += dt
            time_left = max(0, time_left - dt)
            hit_cool = max(0, hit_cool - dt)

            scroll_v = SCROLL_SPEED_BASE + SCROLL_SPEED_GROWTH*total_t
            bg_scroll += scroll_v * dt

            accel_t += dt
            if accel_t >= SPAWN_ACCEL_EVERY:
                accel_t = 0
                cloud_period = max(0.2, cloud_period*SPAWN_ACCEL_FACTOR)
                house_period = max(0.32, house_period*SPAWN_ACCEL_FACTOR)

            cloud_t += dt
            if cloud_t >= cloud_period:
                cloud_t = 0
                w,h = CLOUD_SIZE
                x = WIDTH + w
                y = random.randint(h, HEIGHT-h)
                vx = -scroll_v * random.uniform(0.85,1.15)
                clouds.append(Cloud(x,y,vx,SPR_cloud))

            house_t += dt
            if house_t >= house_period:
                house_t = 0
                w,h = HOUSE_SIZE
                x = WIDTH + w
                y = random.randint(h, HEIGHT-h)
                vx = -(SCROLL_SPEED_BASE*0.9)*random.uniform(0.92,1.12)
                houses.append(House(x,y,vx,SPR_home))

            for c in clouds: c.x += c.vx*dt
            for h in houses: h.x += h.vx*dt

            before = len(houses)
            houses = [h for h in houses if not aabb(player.rect(), h.rect())]
            got = before - len(houses)
            if got:
                score += got

            if hit_cool <= 0:
                hit = [c for c in clouds if aabb(player.rect(), c.rect())]
                if hit:
                    for c in hit:
                        clouds.remove(c)
                    time_left = max(0, time_left - PENALTY_TIME)
                    hit_cool = HIT_COOLDOWN

            clouds = [c for c in clouds if c.x + CLOUD_SIZE[0] > -80]
            houses = [h for h in houses if h.x + HOUSE_SIZE[0] > -60]

        # ------------------- 성공/실패 판정 -------------------
        if time_left <= 0:

            # 시간 종료 → 결과 판단
            REQUIRED_SCORE = 20   # 원하는 점수 기준 설정 (원하면 바꿔!!!!)

            if score >= REQUIRED_SCORE:
                # --- 성공 → ending.py ---
                ending_path = os.path.join(os.path.dirname(__file__), "ending.py")

                pg.display.quit()
                pg.quit()

                os.execl(sys.executable, sys.executable, ending_path)

            else:
                # --- 실패 → fail.py ---
                pg.display.quit()
                pg.quit()

                run_fail_screen(stage=4)

            return


        # ------------------- 랜더. 랜더스? -------------------
        draw_bg(bg_scroll)

        for c in clouds:
            screen.blit(c.img, c.img.get_rect(center=(int(c.x),int(c.y))))

        for h in houses:
            screen.blit(h.img, h.img.get_rect(center=(int(h.x),int(h.y))))

        screen.blit(player.img, player.img.get_rect(center=(int(player.x),int(player.y))))

        screen.blit(font.render(f"⏱ {time_left:05.2f}s   🎁 {score}", True,(255,255,255)), (15,15))

        pg.display.flip()

    pg.quit()


if __name__ == "__main__":
    main()
