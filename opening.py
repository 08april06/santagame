# opening.py
import pygame as pg
import sys, os
pg.mixer.pre_init(44100, -16, 2, 512)
pg.mixer.init()

SFX_CLICK = pg.mixer.Sound("assets/sfx/pop.mp3")
SFX_CLICK.set_volume(0.6)

WIDTH, HEIGHT = 800, 600
WOOD_TOP = HEIGHT - 170


def load_img(local_name):
    path = os.path.join("assets", "htimages", local_name)
    return pg.image.load(path).convert_alpha()


def opening_scene():
    pg.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("산타 게임 - 오프닝")

    clock = pg.time.Clock()

    # 문자 함수.
    def draw_text(surface, text, size, x, y, color=(0, 0, 0), width=650):
        font = pg.font.SysFont("malgungothic", size, True)
        words = text.split(" ")
        lines = []
        current = ""

        for w in words:
            test = current + w + " "
            if font.size(test)[0] > width:
                lines.append(current)
                current = w + " "
            else:
                current = test
        lines.append(current)

        yy = y
        for line in lines:
            txt = font.render(line, True, color)
            rect = txt.get_rect(center=(x, yy))
            surface.blit(txt, rect)
            yy += size + 4

    # 버튼 클랴스
    class Btn:
        def __init__(self, x, y, w, h, text, callback):
            self.rect = pg.Rect(x, y, w, h)
            self.text = text
            self.callback = callback

        def draw(self, surf):
            mouse = pg.mouse.get_pos()
            hover = self.rect.collidepoint(mouse)
            color = (255, 255, 255) if hover else (235, 235, 235)
            pg.draw.rect(surf, color, self.rect, border_radius=10)

            font = pg.font.SysFont("malgungothic", 22, True)
            txt = font.render(self.text, True, (0, 0, 0))
            surf.blit(txt, txt.get_rect(center=self.rect.center))

        def handle(self, event):
            if event.type == pg.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
                self.callback()

    # 나애. 뺑이친. 내 . 노고들. <3 <3 <#
    scenes = [
        {"bg": "chap1back1.webp", "text": "(서기 99999년…)"},
        {"bg": "chap1back1.webp", "text": "(인류는 AI의 발전속도를 따라잡지 못하고)"},
        {"bg": "chap1back1.webp", "text": "(AI에게 침략당하게 된다)"},
        {"bg": "chap1back2.webp", "text": "(...서울 관악구 호암로 546)"},
        {"bg": "chap1back2.webp", "text": "(여기엔 아직 취업을 못한 한 개발자가 있었다.)",
         "left": {"src": "crying.webp", "width": 240, "x": 40, "dy": 40}},
        {"bg": "chap1back2.webp", "text": "(컴퓨터에서 알람이 울린다)",
         "left": {"src": "crying.webp", "width": 240, "x": 40, "dy": 40}},
        {"bg": "chap1back3.webp", "text": "엥 뭐야 이게",
         "left": {"src": "crying.webp", "width": 240, "x": 40, "dy": 40}},
        {"bg": "chap1back3.webp", "text": "광고인가?",
         "left": {"src": "omg.webp", "width": 240, "x": 40, "dy": 40}},
        {"bg": "chap1back3.webp", "text": "(마우스를 클릭하는 순간 어디론가 가버렸다!)"},
        {"bg": "chap1back4.webp", "text": "아악 머리야,, 여기가 어디지",
         "right": {"src": "headache.webp", "width": 240, "x": 40, "dy": 40}},
        {
            "bg": "chap1back4.webp",
            "text": "자네 혹시 알바 해보지 않겠나",
            "text_color": (255, 0, 0),
            "left": {"src": "santa1.png", "width": 210, "x": 50, "dy": 78},
            "right": {"src": "aang.png",  "width": 210, "x": 40, "dy": 55}
        },
        {
            "bg": "chap1back4.webp",
            "text": "누구신데요,,, 저 집에 보내줘요,,,",
            "left": {"src": "santa1.png","width": 210, "x": 50, "dy": 78},
            "right":{"src":"omg2.png","width":170,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "나라네 산타클로스",
            "text_color": (255, 0, 0),
            "left":{"src":"santa2.png","width":220,"x":50, "dy": 68},
            "right":{"src":"omg2.png","width":170,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "하 무슨 소리야,,, 신고할게요",
            "left":{"src":"santa2.png","width":220,"x":50, "dy": 68},
            "right":{"src":"eww.png","width":180,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "게다가 요즘 같은 시대에 누가 사람을 써요",
            "left":{"src":"santa1.png","width":210,"x":50, "dy": 78},
            "right":{"src":"omg2.png","width":170,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "사실은 나도 AI를 써보긴 했네",
            "text_color": (255, 0, 0),   # 빨강
            "left":{"src":"santa1.png","width":210,"x":50, "dy": 78},
            "right":{"src":"omg2.png","width":170,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "하지만 중국인들에게 사기를 당했었지,,,",
            "text_color": (255, 0, 0),   # 빨강
            "left":{"src":"santa1.png","width":210,"x":50, "dy": 78},
            "right":{"src":"omg2.png","width":170,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "그래서 자네를 데려온거라네",
            "text_color": (255, 0, 0),   # 빨강
            "left":{"src":"santa3.png","width":185,"x":50, "dy": 47},
            "right":{"src":"omg2.png","width":170,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "하 됐어요 저 갈래요 그냥",
            "left":{"src":"santa1.png","width":210,"x":50, "dy": 78},
            "right":{"src":"eww.png","width":180,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "잠깐만! 알바비를 아직 말 안했다네",
            "text_color": (255, 0, 0),
            "left":{"src":"santa1.png","width":210,"x":50, "dy": 78},
            "right":{"src":"eww.png","width":180,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "잠깐만! 알바비를 아직 말 안했다네",
            "text_color": (255, 0, 0),
            "left":{"src":"santa1.png","width":210,"x":50, "dy": 78},
            "right":{"src":"omg2.png","width":170,"x":40, "dy": 38}
        },
        {
            "bg": "chap1back4.webp",
            "text": "한국돈으로 건당 5억 어떤가",
            "text_color": (255, 0, 0),
            "left":{"src":"santa1.png","width":210,"x":50, "dy": 78},
            "right":{"src":"omg3.png","width":170,"x":40, "dy": 38}
        }
    ]

    index = 0
    wood = load_img("wood.png")

    # 다음 다음 넘어가긔여
    def go_story():
        story_path = os.path.join(os.path.dirname(__file__), "story1.py")
        pg.display.quit()
        pg.quit()
        os.execl(sys.executable, sys.executable, story_path)

    def go_next():
        nonlocal index
        index += 1
        if index >= len(scenes):
            go_story()

    next_btn = Btn(WIDTH - 150, HEIGHT - 170, 120, 45, "다음 →", go_next)

    # 루프!!!!!! 언제 빠져나갈 건ㄱ가요.
    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            next_btn.handle(event)

        sc = scenes[index]

        # background
        bg = load_img(sc["bg"])
        bg = pg.transform.scale(bg, (WIDTH, HEIGHT))
        screen.blit(bg, (0, 0))

        # left
        if "left" in sc:
            l = sc["left"]
            img = load_img(l["src"])
            ow, oh = img.get_size()
            target_w = l["width"]
            target_h = int(oh * (target_w / ow))
            img = pg.transform.scale(img, (target_w, target_h))
            y = WOOD_TOP - target_h + 15 + l.get("dy", 0)
            screen.blit(img, (l["x"], y))

        # right
        if "right" in sc:
            r = sc["right"]
            img = load_img(r["src"])
            ow, oh = img.get_size()
            target_w = r["width"]
            target_h = int(oh * (target_w / ow))
            img = pg.transform.scale(img, (target_w, target_h))
            y = WOOD_TOP - target_h + 15 + r.get("dy", 0)
            screen.blit(img, (WIDTH - target_w - r["x"], y))

        # wood bar
        wood_scaled = pg.transform.scale(wood, (720, 150))
        screen.blit(wood_scaled, (WIDTH//2 - 360, HEIGHT - 170))

        # text 색깔 적용 용 용가리
        color = sc.get("text_color", (0, 0, 0))
        draw_text(screen, sc["text"], 25, WIDTH//2, HEIGHT - 90, color)

        # next벝튼
        next_btn.draw(screen)

        pg.display.flip()
        clock.tick(60)

    pg.quit()


if __name__ == "__main__":
    opening_scene()
