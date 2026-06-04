import pygame


class UI:
    def __init__(self):
        self.font = pygame.font.SysFont(None, 24)

    def draw_hud(self, screen, player, oxygen, battery, state, sector=None):
        self.draw_bar(screen, 20, 20, 220, 20, oxygen.oxygen_level, (70, 170, 250), "OXYGEN")
        self.draw_bar(screen, 20, 50, 220, 20, battery.battery_level, (250, 220, 100), "BATTERY")
        status = "FLASHLIGHT ON" if player.flashlight_on else "FLASHLIGHT OFF"
        text = self.font.render(status, True, (200, 200, 200))
        screen.blit(text, (20, 85))
        if state == "PLAYING" and sector is not None:
            room = self.font.render(f"Sector {sector}", True, (200, 200, 200))
            screen.blit(room, (20, 110))

    def draw_bar(self, screen, x, y, width, height, value, color, label):
        pygame.draw.rect(screen, (40, 40, 40), (x, y, width, height))
        fill = int(width * (value / 100))
        pygame.draw.rect(screen, color, (x, y, fill, height))
        text = self.font.render(f"{label}: {value}", True, (240, 240, 240))
        screen.blit(text, (x + 4, y - 2))
