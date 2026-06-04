import time


class BatterySystem:
    def __init__(self):
        self.battery_level = 100
        self.last_update = time.time()
        self.rate = 3.0

    def update(self, flashlight_on):
        now = time.time()
        if flashlight_on and now - self.last_update >= self.rate:
            self.battery_level = max(0, self.battery_level - 1)
            self.last_update = now
