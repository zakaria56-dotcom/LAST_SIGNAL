import pygame
import os

GRAVITY = 0.65
MOVE_SPEED = 4
RUN_SPEED = 7
JUMP_SPEED = -18
ANIMATION_FRAME_TIME = 0.12


class Player:
    def __init__(self, start_pos, asset_dir=None):
        self.rect = pygame.Rect(start_pos[0], start_pos[1], 32, 48)
        self.velocity = pygame.Vector2(0, 0)
        self.on_ground = False
        self.flashlight_on = False
        self.crouching = False
        self.health = 100
        self.frames = []
        self.frame_index = 0
        self.animation_timer = 0.0
        self.load_assets(asset_dir)

    def load_assets(self, asset_dir):
        if not asset_dir:
            return
        sprite_path = os.path.join(asset_dir, "sprites", "characters", "player_sheet.png")
        try:
            sheet = pygame.image.load(sprite_path).convert_alpha()
            self.frames = [sheet.subsurface(pygame.Rect(i * 32, 0, 32, 48)).copy() for i in range(3)]
        except pygame.error:
            self.frames = []

    def update(self, keys, level):
        self.handle_input(keys)
        self.apply_gravity()
        self.move(level)

    def animate(self, dt):
        if not self.frames:
            return
        moving = self.velocity.x != 0
        if moving:
            self.animation_timer += dt
            if self.animation_timer >= ANIMATION_FRAME_TIME:
                self.animation_timer -= ANIMATION_FRAME_TIME
                self.frame_index = (self.frame_index + 1) % len(self.frames)
        else:
            self.frame_index = 0
            self.animation_timer = 0.0

    def handle_input(self, keys):
        speed = MOVE_SPEED
        if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
            speed = RUN_SPEED
        if keys[pygame.K_a] or keys[pygame.K_q]:
            self.velocity.x = -speed
        elif keys[pygame.K_d]:
            self.velocity.x = speed
        else:
            self.velocity.x = 0

        if (keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]) and self.on_ground:
            self.crouching = True
            self.velocity.x *= 0.6
        else:
            self.crouching = False

        if keys[pygame.K_SPACE] and self.on_ground:
            self.velocity.y = JUMP_SPEED
            self.on_ground = False

    def apply_gravity(self):
        if not self.on_ground:
            self.velocity.y += GRAVITY
            if self.velocity.y > 16:
                self.velocity.y = 16

    def move(self, level):
        self.rect.x += int(self.velocity.x)
        self.collide(level.platforms, "x")
        self.rect.y += int(self.velocity.y)
        self.on_ground = False
        self.collide(level.platforms, "y")
        self.rect.clamp_ip(level.bounds)

    def collide(self, platforms, direction):
        for platform in platforms:
            if self.rect.colliderect(platform):
                if direction == "x":
                    if self.velocity.x > 0:
                        self.rect.right = platform.left
                    elif self.velocity.x < 0:
                        self.rect.left = platform.right
                    self.velocity.x = 0
                elif direction == "y":
                    if self.velocity.y > 0:
                        self.rect.bottom = platform.top
                        self.on_ground = True
                    elif self.velocity.y < 0:
                        self.rect.top = platform.bottom
                    self.velocity.y = 0

    def toggle_flashlight(self):
        self.flashlight_on = not self.flashlight_on

    def interact(self, level):
        # Use interaction to reset if stuck near door or reach checkpoint.
        if self.rect.colliderect(level.exit_rect):
            self.rect.topleft = level.start_pos

    def draw(self, screen):
        if self.frames:
            screen.blit(self.frames[self.frame_index], self.rect.topleft)
        else:
            color = (180, 180, 255) if not self.crouching else (140, 140, 255)
            pygame.draw.rect(screen, color, self.rect)
        if self.flashlight_on:
            beam = pygame.Surface((200, 200), pygame.SRCALPHA)
            pygame.draw.circle(beam, (255, 255, 224, 120), (100, 100), 100)
            screen.blit(beam, (self.rect.centerx - 100, self.rect.centery - 100))
