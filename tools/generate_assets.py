import os
import math
import numpy as np
import pygame
import soundfile as sf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASSETS = os.path.join(ROOT, "assets")

pygame.init()

# Background image
bg = pygame.Surface((1280, 720))
for y in range(720):
    color = 15 + int(25 * (y / 720))
    bg.fill((color, color + 10, color + 30), rect=pygame.Rect(0, y, 1280, 1))
for star in [(150, 120), (320, 90), (700, 200), (1000, 150), (1180, 80), (480, 320), (820, 420), (220, 520), (630, 610)]:
    pygame.draw.circle(bg, (220, 230, 255), star, 2)
pygame.image.save(bg, os.path.join(ASSETS, "background.png"))

# Ground tile
tile = pygame.Surface((32, 32), pygame.SRCALPHA)
tile.fill((45, 48, 58))
for x in range(0, 32, 8):
    pygame.draw.line(tile, (55, 58, 70), (x, 0), (x, 32))
for y in range(0, 32, 8):
    pygame.draw.line(tile, (50, 53, 63), (0, y), (32, y))
pygame.draw.rect(tile, (75, 80, 95), (0, 24, 32, 8))
pygame.image.save(tile, os.path.join(ASSETS, "sprites", "environment", "ground.png"))

# Player sprite sheet
player_sheet = pygame.Surface((96, 48), pygame.SRCALPHA)
for frame in range(3):
    x = frame * 32
    base = pygame.Rect(x, 0, 32, 48)
    body = pygame.Rect(x + 10, 10, 12, 20)
    leg_offset = 2 - frame
    pygame.draw.rect(player_sheet, (190, 190, 255), body)
    pygame.draw.rect(player_sheet, (90, 90, 120), (x + 12, 30, 8, 14))
    pygame.draw.line(player_sheet, (210, 210, 255), (x + 16, 4), (x + 16, 10), 4)
    pygame.draw.line(player_sheet, (160, 160, 200), (x + 12, 32), (x + 8 + leg_offset, 44), 3)
    pygame.draw.line(player_sheet, (160, 160, 200), (x + 20, 32), (x + 24 - leg_offset, 44), 3)
pygame.image.save(player_sheet, os.path.join(ASSETS, "sprites", "characters", "player_sheet.png"))

# Shade sprite sheet
shade_sheet = pygame.Surface((96, 48), pygame.SRCALPHA)
for frame in range(3):
    x = frame * 32
    body = pygame.Rect(x + 6, 8, 20, 28)
    pygame.draw.ellipse(shade_sheet, (90, 10, 120), body)
    pygame.draw.circle(shade_sheet, (130, 20, 180), (x + 16, 18), 8)
    pygame.draw.circle(shade_sheet, (170, 50, 200), (x + 16, 26), 6)
    for i in range(3):
        drift = (frame - 1) * 2
        pygame.draw.arc(shade_sheet, (140, 40, 190), (x + 4, 24 + i * 6 + drift, 24, 18), math.pi, 2 * math.pi, 2)
pygame.image.save(shade_sheet, os.path.join(ASSETS, "sprites", "characters", "shade_sheet.png"))

# Object icons
battery = pygame.Surface((24, 24), pygame.SRCALPHA)
pygame.draw.rect(battery, (100, 220, 220), (4, 4, 16, 16))
pygame.draw.rect(battery, (70, 180, 180), (6, 6, 12, 12))
pygame.draw.rect(battery, (160, 255, 255), (8, 8, 8, 8))
pygame.image.save(battery, os.path.join(ASSETS, "sprites", "ui", "battery_icon.png"))

oxygen = pygame.Surface((24, 24), pygame.SRCALPHA)
pygame.draw.circle(oxygen, (160, 210, 255), (12, 12), 10)
pygame.draw.circle(oxygen, (220, 250, 255), (12, 12), 5)
pygame.image.save(oxygen, os.path.join(ASSETS, "sprites", "ui", "oxygen_icon.png"))

# Sound effects
sound_dir = os.path.join(ASSETS, "audio", "sfx")
frequency = 44100

def save_tone(filename, frequency_hz, duration, volume=0.35):
    samples = np.linspace(0, duration, int(frequency * duration), endpoint=False)
    data = (volume * np.sin(2 * np.pi * frequency_hz * samples)).astype(np.float32)
    sf.write(os.path.join(sound_dir, filename), data, frequency, format='WAV')

save_tone("flashlight.wav", 880, 0.15, 0.3)
save_tone("jump.wav", 220, 0.18, 0.5)
save_tone("hurt.wav", 140, 0.25, 0.4)

# Ambient music
music_dir = os.path.join(ASSETS, "audio", "music")
length = 12
samples = np.linspace(0, length, int(frequency * length), endpoint=False)
track = (
    0.14 * np.sin(2 * np.pi * 110 * samples)
    + 0.08 * np.sin(2 * np.pi * 220 * samples)
    + 0.04 * np.sin(2 * np.pi * 330 * samples)
)
track *= np.exp(-samples / length) * 0.9
sf.write(os.path.join(music_dir, "ambient.ogg"), track.astype(np.float32), frequency, format='OGG', subtype='VORBIS')

print('Assets generated successfully.')
