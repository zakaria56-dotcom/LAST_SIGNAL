import time


class OxygenSystem:
    def __init__(self):
        self.oxygen_level = 100
        self.last_update = time.time()
        self.rate = 2.0

    def update(self):
        now = time.time()
        if now - self.last_update >= self.rate:
            self.oxygen_level = max(0, self.oxygen_level - 1)
            self.last_update = now
