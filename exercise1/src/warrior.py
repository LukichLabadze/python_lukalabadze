from __future__ import annotations
from .combat_unit import CombatUnit


class Warrior(CombatUnit):

    def move(self, x: int, y: int) -> None:
        self.x, self.y = x, y
        print(f"Warrior moved to ({self.x}, {self.y})")

    def display(self) -> None:
        print(f"Warrior [xp={self.experience_points}, hp={self.hit_points}] at ({self.x},{self.y})")

    def attack(self, target: CombatUnit) -> None:
        print("Warrior attacks!")
        target.take_damage(10)