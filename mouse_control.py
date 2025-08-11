import pyautogui
import time

class MouseControl:
    def __init__(self):
        pyautogui.FAILSAFE = False
        self.last_click_time = 0
        self.click_cooldown = 1.0
        self.screen_w, self.screen_h = pyautogui.size()
        self.blink_threshold = 0.22
        self.scroll_zone = 80
        self.last_scroll_time = 0
        self.scroll_cooldown = 0.7

        # Para suavizar movimento do mouse
        self.prev_x = None
        self.prev_y = None
        self.smooth_factor = 0.3  # 0 = sem suavização, 1 = só o anterior

    def move_mouse(self, x, y, cam_w, cam_h):
        # Normaliza para tela
        screen_x = (x / cam_w) * self.screen_w
        screen_y = (y / cam_h) * self.screen_h

        # Suaviza movimento (interpolação linear)
        if self.prev_x is None:
            self.prev_x, self.prev_y = screen_x, screen_y
        else:
            screen_x = self.prev_x * self.smooth_factor + screen_x * (1 - self.smooth_factor)
            screen_y = self.prev_y * self.smooth_factor + screen_y * (1 - self.smooth_factor)
            self.prev_x, self.prev_y = screen_x, screen_y

        pyautogui.moveTo(int(screen_x), int(screen_y), duration=0)

    def click_if_blink(self, ear):
        now = time.time()
        if ear < self.blink_threshold and (now - self.last_click_time) > self.click_cooldown:
            pyautogui.click()
            self.last_click_time = now
            print("Clique automático detectado!")

    def scroll_if_look(self, y, cam_h):
        now = time.time()
        if (now - self.last_scroll_time) < self.scroll_cooldown:
            return
        if y < self.scroll_zone:
            pyautogui.scroll(480)
            self.last_scroll_time = now
            print("Scroll para cima!")
        elif y > (cam_h - self.scroll_zone):
            pyautogui.scroll(-480)
            self.last_scroll_time = now
            print("Scroll para baixo!")
