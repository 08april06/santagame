# ending.py 

import pygame as pg
import sys, os
pg.mixer.pre_init(44100, -16, 2, 512)
pg.mixer.init()

SFX_CLICK = pg.mixer.Sound("assets/pop.mp3")
SFX_CLICK.set_volume(0.6)

WIDTH, HEIGHT = 800, 600
WOOD_TOP = HEIGHT - 170


def load_img(local_name):
    path = os.path.join("assets", "htimages", local_name)
    return pg.image.load(path).convert_alpha()


def ending_scene():
    pg.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("산타 게임 - 엔딩")

    clock = pg.time.Clock()

    # 이거 그거 문자 색깔 넣기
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

    # 버튼 클래스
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
            if (
                event.type == pg.MOUSEBUTTONDOWN
                and self.rect.collidepoint(event.pos)
            ):
                self.callback()

    # 오우 마이 베이비들.
    scenes = [
        {
            "bg": "chap1back4.webp",
            "text": "하하하 이제 총 20억 주시면 됩니다",
            "left": {"src": "santa1.png", "width": 210, "x": 50, "dy": 78},
            "right": {"src": "haha.webp", "width": 210, "x": 40, "dy": 55},
        },
        {
            "bg": "chap1back4.webp",
            "text": "자네 혹시 정규직 어떤가",
            "text_color": (255, 0, 0),
            "left": {"src": "santa1.png", "width": 210, "x": 50, "dy": 78},
            "right": {"src": "omg2.png", "width": 170, "x": 40, "dy": 38},
        },
        {
            "bg": "chap1back4.webp",
            "text": "허허허",
            "text_color": (255, 0, 0),
            "left": {"src": "santa1.png", "width": 210, "x": 50, "dy": 78},
            "right": {"src": "omg2.png", "width": 170, "x": 40, "dy": 38},
        },
        {
            "bg": "chap1back2.webp",
            "text": "(순간 주인공은 문득 이런 생각이 들었다.)",
            "right": {"src": "eww.png", "width": 180, "x": 40, "dy": 38},
        },
        {
            "bg": "chap1back2.webp",
            "text": "('난 개발자인데 이런 일을 해도 될까?')",
            "right": {"src": "eww.png", "width": 180, "x": 40, "dy": 38},
        },
        {
            "bg": "chap1back2.webp",
            "text": "(하지만 이내 깨달았다)",
            "right": {"src": "eww.png", "width": 180, "x": 40, "dy": 38},
        },
        {
            "bg": "chap1back2.webp",
            "text": "(이 일을 하게 된다면,...)",
            "right": {"src": "eww.png", "width": 180, "x": 40, "dy": 38},
        },
        {
            "bg": "chap1back2.webp",
            "text": "(더 이상 에러를 고치지 않아도 되었다!!)",
            "right": {"src": "haha.webp", "width": 180, "x": 40, "dy": 38},
        },
        {
            "bg": "chap1back4.webp",
            "text": "시간당 20억이면 충분하겠지? 허허",
            "text_color": (225, 0, 0),
            "left": {"src": "santa1.png", "width": 210, "x": 50, "dy": 78},
            "right": {"src": "omg2.png", "width": 170, "x": 40, "dy": 38},
        },
        {
            "bg": "ending_back.webp",
            "text": "맞아요 그는 상당한 돈미새 였답니다",
            "left": {"src": "endingsanta.png", "width": 210, "x": 50, "dy": 78},
            "right": {"src": "endingone.png", "width": 170, "x": 40, "dy": 38},
        },
        {
            "bg": "ending_back2.webp",
            "text": "게임 끝",
        },
    ]

    index = 0
    wood = load_img("wood.png")

    # 다음 다음 버튼이에유
    def go_next():
        nonlocal index
        index += 1
        if index >= len(scenes):
            pg.quit()
            sys.exit()

    next_btn = Btn(WIDTH - 150, HEIGHT - 170, 120, 45, "다음 →", go_next)

    # 메인이당
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            next_btn.handle(event)

        sc = scenes[index]

        # BG
        bg = load_img(sc["bg"])
        bg = pg.transform.scale(bg, (WIDTH, HEIGHT))
        screen.blit(bg, (0, 0))

        # LEFT character
        if "left" in sc:
            l = sc["left"]
            img = load_img(l["src"])
            ow, oh = img.get_size()
            target_w = l["width"]
            target_h = int(oh * (target_w / ow))
            img = pg.transform.scale(img, (target_w, target_h))
            y = WOOD_TOP - target_h + 15 + l.get("dy", 0)
            screen.blit(img, (l["x"], y))

        # RIGHT character
        if "right" in sc:
            r = sc["right"]
            img = load_img(r["src"])
            ow, oh = img.get_size()
            target_w = r["width"]
            target_h = int(oh * (target_w / ow))
            img = pg.transform.scale(img, (target_w, target_h))
            y = WOOD_TOP - target_h + 15 + r.get("dy", 0)
            screen.blit(img, (WIDTH - target_w - r["x"], y))

        # WOOD bar
        wood_scaled = pg.transform.scale(wood, (720, 150))
        screen.blit(wood_scaled, (WIDTH // 2 - 360, HEIGHT - 170))

        # TEXT (색깔 적용!)
        txt_color = sc.get("text_color", (0, 0, 0))
        draw_text(screen, sc["text"], 25, WIDTH // 2, HEIGHT - 90, color=txt_color)

        # BUTTON
        next_btn.draw(screen)

        pg.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    ending_scene()
