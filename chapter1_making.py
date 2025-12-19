# chapter1_making.py — Rhythm Game Final Version with HITBOX
import os
import pygame as pg
import math
import sys

# ===== 실패 화면 연결 =====
from fail import run_fail_screen

# ===== 기본 설정 =====
WIDTH, HEIGHT = 800, 600
FPS = 60
LANES = 4
LANE_WIDTH = WIDTH // LANES
JUDGE_Y = HEIGHT - 140

KEYS = {
    pg.K_1: 0,
    pg.K_2: 1,
    pg.K_3: 2,
    pg.K_4: 3
}

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

MISS_LIMIT = 20


# ==========================================
#   Note 객체
# ==========================================
class Note:
    def __init__(self, t_ms, lane):
        self.t = t_ms
        self.lane = lane
        self.y = -200
        self.spawned = False
        self.hit = False


# ===== 판정 로직 =====
class Judge:
    def __init__(self):
        self.perfect = 80
        self.good = 150

    def grade(self, diff):
        diff = abs(diff)
        if diff <= self.perfect:
            return "PERFECT"
        if diff <= self.good:
            return "GOOD"
        return "MISS"


judge = Judge()

# ===== 채보 =====
chart_notes_ms = [
    (1711, 0),(1907, 1),(2152, 2),(2370, 3),(2619, 2),(3383, 1),(3662, 1),
    (3910, 0),(4140, 1),(4403, 3),(4682, 2),(5744, 2),(5995, 0),(6258, 0),
    (6505, 1),(6788, 3),(7821, 2),(8069, 3),(8338, 1),(8585, 2),(8863, 2),
    (9443, 2),(9975, 2),(10224, 1),(10469, 1),(10729, 2),(10975, 3),(11884, 0),
    (12115, 0),(12335, 0),(12568, 3),(12833, 2),(13082, 3),(13896, 3),(14079, 3),
    (14246, 2),(14512, 2),(14744, 2),(14990, 1),(15223, 1),(15569, 2),(15723, 1),
    (16005, 0),(16257, 3),(16527, 2),(16778, 1),(17028, 0),(17307, 0),(18386, 2),
    (18634, 3),(18902, 1),(19467, 0),(19715, 1),(19965, 3),(20529, 2),(20775, 3),
    (21022, 0),(21272, 0),(21521, 2),(22547, 3),(22813, 3),(23096, 2),(23513, 0),
    (23664, 0),(23944, 2),(24172, 3),(24501, 2),(24731, 3),(24980, 1),(25215, 0),
    (25468, 1),(25730, 2),(26274, 3),(26819, 3),(27067, 3),(27315, 2),(27852, 1),
    (28087, 0),(28335, 2),(28911, 2),(29158, 2),(29406, 2),(29656, 1),(29922, 1),
    (30985, 0),(31218, 0),(31485, 0),(31812, 3),(32009, 3),(32258, 3),(32543, 2),
    (32811, 2),(33075, 0),(33322, 1),(33601, 1),(33867, 1),(34149, 3),(37872, 1),
    (38137, 0),(38386, 1),(38555, 0),(38821, 3),(38985, 2),(39298, 3),(39631, 2),
    (40046, 1),(40428, 1),(40724, 0),(40906, 0),(41157, 3),(41323, 1),(41692, 3),
    (42058, 2),(42437, 1),(42803, 0),(43102, 0),(43252, 1),(43485, 3),(43618, 2),
    (43969, 2),(44299, 3),(44597, 0),(44746, 0),(45112, 0),(45475, 3),(45839, 2),
    (47397, 1),(47745, 0),(48546, 1),(48905, 2),(49710, 3),(49991, 0),(50122, 0),
    (50498, 1),(50879, 3),(51222, 2),(51556, 3),(52008, 0),(52388, 0),(53172, 3),
    (53555, 3),(54305, 2),(54591, 2),(54758, 1),(55108, 1),(55955, 1),(56286, 0),
    (56671, 3),(56937, 1),(57104, 2),(57356, 0),(57525, 2),(57874, 2),(58276, 3),
    (58640, 3),(59006, 3),(59307, 2),(59473, 1),(59722, 0),(59871, 0),(60206, 2),
    (60543, 2),(60942, 0),(61309, 3),(61607, 0),(61753, 1),(62019, 0),(62169, 2),
    (62520, 3),(62900, 3),(63181, 2),(63332, 0),(63682, 0),(64064, 1),(64392, 2),
    (65611, 2),(65945, 3),(66228, 1),(66394, 1),(66648, 0),(66814, 2),(67192, 3),
    (67522, 0),(67917, 2),(68313, 1),(68611, 2),(68776, 1),(69010, 1),(69173, 2),
    (69456, 0),(69839, 3),(70241, 0),(70627, 2),(70923, 0),(71071, 1),(71323, 2),
    (71472, 3),(71819, 1),(72132, 0),(72450, 1),(72603, 2),(72956, 3),(73320, 2),
    (73701, 1)
]

NOTE_SPEED = 440


# ============================================================
#                      GAME LOOP
# ============================================================
def run():
    pg.init()
    pg.mixer.pre_init(44100, -16, 2, 512)

    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("Chapter 1 Rhythm Game")
    clock = pg.time.Clock()

    base = os.path.dirname(os.path.abspath(__file__))
    assets = os.path.join(base, "assets")
    draw = os.path.join(assets, "draw")

    # ===== 배경 =====
    bg = pg.image.load(os.path.join(draw, "chap1.png")).convert()
    bg = pg.transform.scale(bg, (WIDTH, HEIGHT))

    # ===== 노트 이미지 =====
    note_imgs = []
    for i in range(1, 5):
        p = os.path.join(draw, f"chap1line{i}.png")
        img = pg.image.load(p).convert_alpha()
        img = pg.transform.smoothscale(img, (48, 48))
        note_imgs.append(img)

    # ===== 음악 =====
    music_path = os.path.join(assets, "chap1song.mp3")
    pg.mixer.music.load(music_path)

    notes = [Note(t, lane) for (t, lane) in chart_notes_ms]

    pg.mixer.music.play()
    start_time = pg.time.get_ticks()

    score = 0
    miss_count = 0

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        now = pg.time.get_ticks() - start_time

        # ===== 이벤트 =====
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

            if event.type == pg.KEYDOWN and event.key in KEYS:
                lane = KEYS[event.key]

                HITBOX_TOP = JUDGE_Y - 60
                HITBOX_BOTTOM = JUDGE_Y + 60

                candidates = []
                for n in notes:
                    if (
                        n.spawned and not n.hit and n.lane == lane
                        and abs(now - n.t) <= 200
                        and HITBOX_TOP <= n.y <= HITBOX_BOTTOM
                    ):
                        candidates.append(n)

                if candidates:
                    n0 = min(candidates, key=lambda x: abs(now - x.t))
                    diff = now - n0.t
                    res = judge.grade(diff)

                    # 히트박스 안이면 최소 GOOD
                    if HITBOX_TOP <= n0.y <= HITBOX_BOTTOM:
                        res = "GOOD"

                    if res == "PERFECT":
                        score += 1000
                        n0.hit = True
                    elif res == "GOOD":
                        score += 600
                        n0.hit = True
                    else:
                        miss_count += 1

        # ===== MISS 누적 → 실패 =====
        if miss_count >= MISS_LIMIT:
            pg.mixer.music.stop()
            pg.quit()
            run_fail_screen(stage=1)
            return

        # ===== 화면 =====
        screen.blit(bg, (0, 0))

        # ===== 레인 구분선 =====
        for i in range(1, LANES):
            x = i * LANE_WIDTH
            pg.draw.line(screen, (0, 0, 0), (x, 0), (x, HEIGHT), 3)

        alive = False

        for n in notes:
            if not n.spawned and now >= n.t - 1000:
                n.spawned = True
                n.y = JUDGE_Y - NOTE_SPEED

            if n.spawned and not n.hit:
                alive = True
                n.y += NOTE_SPEED * dt
                cx = n.lane * LANE_WIDTH + LANE_WIDTH // 2

                rect = note_imgs[n.lane].get_rect(center=(cx, n.y))
                screen.blit(note_imgs[n.lane], rect)

                if n.y > JUDGE_Y:
                    n.hit = True
                    miss_count += 1

        # ===== 판정선 =====
        pg.draw.line(screen, (0, 200, 255), (0, JUDGE_Y), (WIDTH, JUDGE_Y), 4)

        # ===== HUD =====
        font_hud = pg.font.SysFont("malgungothic", 26)
        hud = font_hud.render(
            f"Score {score}   MISS {miss_count}/{MISS_LIMIT}",
            True, WHITE
        )
        screen.blit(hud, (10, 10))

        pg.display.flip()

        if not pg.mixer.music.get_busy() and not alive:
            running = False

    pg.quit()

    if miss_count >= MISS_LIMIT:
        run_fail_screen(stage=1)
        return

    story_path = os.path.join(os.path.dirname(__file__), "story2.py")
    os.execl(sys.executable, sys.executable, story_path)


if __name__ == "__main__":
    run()
