import pygame


class LightSource:
    def __init__(self, rect, active=True):
        self.rect = rect
        self.active = active


class Level:
    def __init__(self, width, height, sector):
        self.sector = sector
        self.bounds = pygame.Rect(0, 0, width, height)
        self.start_pos = self.build_start_pos(width, height, sector)
        self.exit_rect = self.build_exit_rect(width, height, sector)
        self.platforms = self.build_platforms(width, height, sector)
        self.lights = self.build_lights(width, height, sector)

    def build_start_pos(self, width, height, sector):
        if sector == 1:
            return (120, height - 180)
        if sector == 2:
            return (100, height - 180)
        if sector == 3:
            return (80, height - 180)
        return (120, height - 180)

    def build_exit_rect(self, width, height, sector):
        if sector == 1:
            return pygame.Rect(width - 160, height - 140, 80, 120)
        if sector == 2:
            return pygame.Rect(width - 140, height - 220, 80, 120)
        if sector == 3:
            return pygame.Rect(width - 180, height - 380, 80, 120)
        return pygame.Rect(width - 160, height - 140, 80, 120)

    def build_platforms(self, width, height, sector):
        platforms = [pygame.Rect(0, height - 40, width, 40)]
        if sector == 1:
            platforms.extend([
                pygame.Rect(160, height - 160, 280, 30),
                pygame.Rect(520, height - 260, 320, 30),
                pygame.Rect(920, height - 180, 240, 30),
                pygame.Rect(1040, height - 340, 180, 30),
                pygame.Rect(300, height - 420, 220, 30),
            ])
        elif sector == 2:
            platforms.extend([
                pygame.Rect(0, height - 120, 220, 30),
                pygame.Rect(280, height - 240, 260, 30),
                pygame.Rect(640, height - 320, 220, 30),
                pygame.Rect(960, height - 200, 240, 30),
                pygame.Rect(700, height - 480, 220, 30),
            ])
        elif sector == 3:
            platforms.extend([
                pygame.Rect(180, height - 160, 260, 30),
                pygame.Rect(520, height - 240, 240, 30),
                pygame.Rect(860, height - 300, 260, 30),
                pygame.Rect(560, height - 420, 180, 30),
                pygame.Rect(980, height - 520, 220, 30),
            ])
        return platforms

    def build_lights(self, width, height, sector):
        lights = []
        if sector == 1:
            lights.extend([
                LightSource(pygame.Rect(220, 520, 120, 120), active=True),
                LightSource(pygame.Rect(580, 360, 120, 120), active=False),
                LightSource(pygame.Rect(980, 520, 120, 120), active=True),
            ])
        elif sector == 2:
            lights.extend([
                LightSource(pygame.Rect(60, 520, 120, 120), active=True),
                LightSource(pygame.Rect(720, 360, 120, 120), active=False),
                LightSource(pygame.Rect(980, 520, 120, 120), active=True),
            ])
        elif sector == 3:
            lights.extend([
                LightSource(pygame.Rect(220, 520, 120, 120), active=False),
                LightSource(pygame.Rect(540, 300, 120, 120), active=True),
                LightSource(pygame.Rect(980, 520, 120, 120), active=False),
            ])
        return lights

    def player_in_light(self, player_rect):
        for light in self.lights:
            if light.active and player_rect.colliderect(light.rect):
                return True
        return False

    def enemy_positions(self):
        if self.sector == 1:
            return [(900, 520), (500, 200)]
        if self.sector == 2:
            return [(700, 500), (420, 250)]
        if self.sector == 3:
            return [(820, 520), (560, 340), (250, 220)]
        return [(900, 520), (500, 200)]

    def draw(self, screen, tile_image=None, background_image=None):
        if background_image is not None:
            screen.blit(background_image, (0, 0))
        else:
            screen.fill((12, 12, 20))

        if tile_image is not None:
            for platform in self.platforms:
                for x in range(platform.left, platform.right, tile_image.get_width()):
                    for y in range(platform.top, platform.bottom, tile_image.get_height()):
                        screen.blit(tile_image, (x, y))
        else:
            for platform in self.platforms:
                pygame.draw.rect(screen, (58, 58, 70), platform)

        for light in self.lights:
            color = (200, 200, 130) if light.active else (60, 60, 70)
            pygame.draw.ellipse(screen, color, light.rect)
            if light.active:
                overlay = pygame.Surface((light.rect.width, light.rect.height), pygame.SRCALPHA)
                pygame.draw.circle(overlay, (255, 255, 200, 80), (light.rect.width // 2, light.rect.height // 2), light.rect.width // 2)
                screen.blit(overlay, light.rect.topleft)
        pygame.draw.rect(screen, (220, 50, 50), self.exit_rect)
