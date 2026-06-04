import sys
import os
import pygame
from .player import Player
from .level import Level
from .enemy import Shade
from .oxygen_system import OxygenSystem
from .battery_system import BatterySystem
from .ui import UI
from .save_system import SaveSystem

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60


class Game:
    MENU = "MENU"
    PLAYING = "PLAYING"
    GAME_OVER = "GAME_OVER"
    VICTORY = "VICTORY"

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Last Signal")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.asset_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets"))
        self.tile_ground = pygame.image.load(os.path.join(self.asset_dir, "sprites", "environment", "ground.png")).convert_alpha()
        self.background = pygame.image.load(os.path.join(self.asset_dir, "background.png")).convert()
        try:
            pygame.mixer.music.load(os.path.join(self.asset_dir, "audio", "music", "ambient.ogg"))
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play(-1)
        except pygame.error:
            pass
        self.state = self.MENU
        self.current_sector = 0
        self.levels = self.build_levels()
        self.load_level(self.current_sector)
        self.ui = UI()
        self.save_system = SaveSystem()

    def build_levels(self):
        return [
            Level(SCREEN_WIDTH, SCREEN_HEIGHT, sector=1),
            Level(SCREEN_WIDTH, SCREEN_HEIGHT, sector=2),
            Level(SCREEN_WIDTH, SCREEN_HEIGHT, sector=3),
        ]

    def load_level(self, index):
        self.level = self.levels[index]
        self.player = Player(self.level.start_pos, self.asset_dir)
        self.oxygen = OxygenSystem()
        self.battery = BatterySystem()
        self.enemies = [Shade(pos) for pos in self.level.enemy_positions()]

    def reset(self):
        self.current_sector = 0
        self.load_level(self.current_sector)
        self.state = self.PLAYING

    def run(self):
        while True:
            self.handle_events()
            if self.state == self.PLAYING:
                self.update()
            self.draw()
            self.clock.tick(FPS)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if self.state == self.MENU and event.key == pygame.K_RETURN:
                    self.state = self.PLAYING
                elif self.state in (self.GAME_OVER, self.VICTORY) and event.key == pygame.K_RETURN:
                    self.reset()
                elif self.state == self.PLAYING and event.key == pygame.K_f:
                    self.player.toggle_flashlight()
                elif self.state == self.PLAYING and event.key == pygame.K_e:
                    self.player.interact(self.level)

    def update(self):
        keys = pygame.key.get_pressed()
        self.player.update(keys, self.level)
        self.player.animate(self.clock.get_time() / 1000.0)
        self.battery.update(self.player.flashlight_on)
        self.oxygen.update()

        if self.oxygen.oxygen_level <= 0:
            self.state = self.GAME_OVER
        if self.player.flashlight_on and self.battery.battery_level <= 0:
            self.player.flashlight_on = False

        light_active = self.player.flashlight_on or self.level.player_in_light(self.player.rect)
        for enemy in self.enemies:
            enemy.update(self.player, light_active, self.level)
            if enemy.rect.colliderect(self.player.rect) and not light_active:
                self.state = self.GAME_OVER

        if self.player.rect.colliderect(self.level.exit_rect):
            if self.current_sector < len(self.levels) - 1:
                self.current_sector += 1
                self.load_level(self.current_sector)
            else:
                self.state = self.VICTORY

    def draw(self):
        self.level.draw(self.screen, self.tile_ground, self.background)
        self.player.draw(self.screen)
        for enemy in self.enemies:
            enemy.draw(self.screen)
        self.draw_darkness()
        self.ui.draw_hud(self.screen, self.player, self.oxygen, self.battery, self.state, self.level.sector)
        if self.state == self.MENU:
            self.draw_menu()
        elif self.state == self.GAME_OVER:
            self.draw_end_screen("GAME OVER")
        elif self.state == self.VICTORY:
            self.draw_end_screen("VICTORY")
        pygame.display.flip()

    def draw_darkness(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        spotlight_radius = 120
        if self.player.flashlight_on:
            spotlight_radius = 200
        light_surface = pygame.Surface((spotlight_radius * 2, spotlight_radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(light_surface, (0, 0, 0, 0), (spotlight_radius, spotlight_radius), spotlight_radius)
        pygame.draw.circle(light_surface, (0, 0, 0, 180), (spotlight_radius, spotlight_radius), spotlight_radius, width=30)
        overlay.blit(light_surface, (self.player.rect.centerx - spotlight_radius, self.player.rect.centery - spotlight_radius), special_flags=pygame.BLEND_RGBA_SUB)
        self.screen.blit(overlay, (0, 0))

    def draw_menu(self):
        title = self.font.render("LAST SIGNAL", True, (255, 255, 255))
        hint = self.font.render("Press ENTER to begin", True, (200, 200, 200))
        self.screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 200))
        self.screen.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, 280))

    def draw_end_screen(self, text):
        label = self.font.render(text, True, (255, 100, 100))
        hint = self.font.render("Press ENTER to restart", True, (220, 220, 220))
        self.screen.blit(label, (SCREEN_WIDTH // 2 - label.get_width() // 2, 260))
        self.screen.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, 320))


if __name__ == "__main__":
    Game().run()
