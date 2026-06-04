import pygame
import random

PATROL = "PATROL"
CHASE = "CHASE"
RETREAT = "RETREAT"


class Shade:
    def __init__(self, pos):
        self.rect = pygame.Rect(pos[0], pos[1], 34, 46)
        self.velocity = pygame.Vector2(2, 0)
        self.state = PATROL
        self.detection_radius = 250
        self.speed = 2

    def update(self, player, light_active, level):
        distance = pygame.Vector2(player.rect.center).distance_to(self.rect.center)
        in_dark = not light_active and not level.player_in_light(player.rect)

        if in_dark and distance < self.detection_radius:
            self.state = CHASE
        elif light_active and distance < 120:
            self.state = RETREAT
        else:
            self.state = PATROL

        if self.state == CHASE:
            self.chase(player)
        elif self.state == RETREAT:
            self.retreat(player)
        else:
            self.patrol(level)

        self.move(level)

    def chase(self, player):
        direction = player.rect.centerx - self.rect.centerx
        self.velocity.x = self.speed if direction > 0 else -self.speed

    def retreat(self, player):
        direction = player.rect.centerx - self.rect.centerx
        self.velocity.x = -self.speed if direction > 0 else self.speed

    def patrol(self, level):
        collided = False
        for platform in level.platforms:
            if self.rect.colliderect(platform):
                collided = True
                break
        if self.rect.left <= level.bounds.left or self.rect.right >= level.bounds.right or collided:
            self.velocity.x *= -1

    def move(self, level):
        self.rect.x += int(self.velocity.x)
        for platform in level.platforms:
            if self.rect.colliderect(platform):
                if self.velocity.x > 0:
                    self.rect.right = platform.left
                elif self.velocity.x < 0:
                    self.rect.left = platform.right
                self.velocity.x *= -1

    def draw(self, screen):
        color = (220, 60, 20)
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.circle(screen, (255, 120, 60, 120), self.rect.center, 20, 2)
