import tkinter as tk
from tkinter import messagebox
from datetime import datetime

BG_KEY = "#ff00ff"
BLACK = "#050505"
PANEL = "#111111"
CARD = "#1b1b1b"
WHITE = "#f4f4f4"
MUTED = "#a5a5a5"

class IslandOS:
    def __init__(self, root):
        self.root = root
        self.expanded = False
        self.page = "home"
        self.blink = False
        self.look = 0
        self.width = 560
        self.height = 76
        root.title("IslandOS")
        root.overrideredirect(True)
        root.configure(bg=BG_KEY)
        root.attributes("-topmost", True)
        try:
            root.attributes("-transparentcolor", BG_KEY)
        except tk.TclError:
            pass
        self.canvas = tk.Canvas(root, width=self.width, height=self.height,
                                bg=BG_KEY, highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.on_click)
        self.resize()
        self.draw()
        self.update_clock()
        self.animate()
        root.bind("<Escape>", lambda e: self.collapse())

    def rounded(self, x1, y1, x2, y2, r, fill, outline=""):
        c = self.canvas
        c.create_arc(x1, y1, x1+2*r, y1+2*r, start=90, extent=90,
                     fill=fill, outline=outline, style="pieslice")
        c.create_arc(x2-2*r, y1, x2, y1+2*r, start=0, extent=90,
                     fill=fill, outline=outline, style="pieslice")
        c.create_arc(x2-2*r, y2-2*r, x2, y2, start=270, extent=90,
                     fill=fill, outline=outline, style="pieslice")
        c.create_arc(x1, y2-2*r, x1+2*r, y2, start=180, extent=90,
                     fill=fill, outline=outline, style="pieslice")
        c.create_rectangle(x1+r, y1, x2-r, y2, fill=fill, outline=outline)
        c.create_rectangle(x1, y1+r, x2, y2-r, fill=fill, outline=outline)

    def draw_eyes(self, x=52, y=37):
        c = self.canvas
        if self.blink:
            for dx in (0, 29):
                c.create_line(x+dx-8, y, x+dx+8, y, fill=WHITE, width=3,
                              capstyle=tk.ROUND)
            return
        for dx in (0, 29):
            c.create_oval(x+dx-10, y-11, x+dx+10, y+11,
                          fill="#f5f2ff", outline="")
            pupil_shift = self.look
            c.create_oval(x+dx-2+pupil_shift, y-7, x+dx+7+pupil_shift, y+6,
                          fill="#171321", outline="")
            c.create_oval(x+dx+2+pupil_shift, y-5, x+dx+5+pupil_shift, y-2,
                          fill="white", outline="")
            # subtle upper lashes
            c.create_line(x+dx-8, y-10, x+dx-12, y-14, fill="#f5f2ff", width=1)
            c.create_line(x+dx-2, y-11, x+dx-3, y-15, fill="#f5f2ff", width=1)

    def draw(self):
        c = self.canvas
        c.delete("all")
        if not self.expanded:
            self.rounded(0, 4, self.width, 72, 34, BLACK)
            self.draw_eyes()
            c.create_text(280, 38, text=datetime.now().strftime("%H:%M"),
                          fill=WHITE, font=("Segoe UI", 18, "normal"))
            c.create_text(475, 38, text="☁  —°", fill=WHITE,
                          font=("Segoe UI", 15, "normal"))
            c.create_text(530, 38, text="", fill=WHITE)
        else:
            self.rounded(0, 4, self.width, 72, 34, BLACK)
            self.draw_eyes()
            c.create_text(280, 38, text=datetime.now().strftime("%H:%M"),
                          fill=WHITE, font=("Segoe UI", 18, "normal"))
            c.create_text(475, 38, text="☁  —°", fill=WHITE,
                          font=("Segoe UI", 15, "normal"))
            self.rounded(0, 82, self.width, 420, 22, PANEL)
            if self.page == "home":
                c.create_text(28, 111, text="IslandOS", anchor="w", fill=WHITE,
                              font=("Segoe UI", 16, "bold"))
                c.create_text(525, 111, text="⚙ Настройки", anchor="e", fill=WHITE,
                              font=("Segoe UI", 10))
                items = ["Музыка", "Полка файлов", "История буфера", "Рисование поверх экрана",
                         "Скриншоты", "Запись экрана", "Уведомления Windows"]
                positions = [(18, 145), (292, 145), (18, 205), (292, 205),
                             (18, 265), (292, 265), (18, 325)]
                for label, (x, y) in zip(items, positions):
                    self.rounded(x, y, x+250, y+48, 12, CARD)
                    c.create_text(x+16, y+24, text=label, anchor="w", fill=WHITE,
                                  font=("Segoe UI", 11))
                c.create_text(525, 393, text="Нажми Esc, чтобы свернуть", anchor="e",
                              fill=MUTED, font=("Segoe UI", 9))
            else:
                c.create_text(24, 110, text="Настройки", anchor="w", fill=WHITE,
                              font=("Segoe UI", 16, "bold"))
                c.create_text(525, 110, text="← Назад", anchor="e", fill=WHITE,
                              font=("Segoe UI", 10))
                settings = ["Интерфейс", "Функции", "Прочее", "Запись экрана"]
                for i, label in enumerate(settings):
                    y = 145 + i*58
                    self.rounded(18, y, 542, y+46, 12, CARD)
                    c.create_text(36, y+23, text=label, anchor="w", fill=WHITE,
                                  font=("Segoe UI", 11))
                c.create_text(28, 386, text="Запись: планируем 1080p / 30 FPS / AMD, если поддерживается",
                              anchor="w", fill=MUTED, font=("Segoe UI", 8))

    def on_click(self, event):
        x, y = event.x, event.y
        if not self.expanded:
            self.expanded = True
            self.page = "home"
        elif y < 76 and x > 430:
            self.page = "settings"
        elif self.page == "settings" and y < 140 and x > 450:
            self.page = "home"
        elif self.page == "home" and y < 130 and x > 420:
            self.page = "settings"
        self.resize()
        self.draw()

    def resize(self):
        sw = self.root.winfo_screenwidth()
        h = 430 if self.expanded else 76
        self.root.geometry(f"{self.width}x{h}+{(sw-self.width)//2}+8")
        self.canvas.config(width=self.width, height=h)

    def collapse(self):
        self.expanded = False
        self.page = "home"
        self.resize()
        self.draw()

    def update_clock(self):
        if self.root.winfo_exists():
            if not self.expanded:
                self.draw()
            self.root.after(1000, self.update_clock)

    def animate(self):
        # Gentle blink only; audio-reactive movement will be added in a later stage.
        self.blink = True
        self.draw()
        self.root.after(140, self.finish_blink)

    def finish_blink(self):
        self.blink = False
        self.draw()
        self.root.after(4200, self.animate)

if __name__ == "__main__":
    root = tk.Tk()
    app = IslandOS(root)
    root.mainloop()
