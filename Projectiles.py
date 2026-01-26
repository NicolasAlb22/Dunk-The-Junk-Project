import math

class Projectile:
    def __init__(self, x, y, speed, angle_deg, gravity=20):
        self.x = x
        self.y = y

        angle = math.radians(angle_deg)
        self.vx = speed * math.cos(angle)
        self.vy = speed * math.sin(angle)

        self.g = gravity

    def update(self, dt):
        # Mise à jour position
        self.x += self.vx * dt
        self.y += self.vy * dt

        # Gravité
        self.vy -= self.g * dt