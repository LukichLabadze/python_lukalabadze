from __future__ import annotations
from .combat_unit import CombatUnit


class Wizard(CombatUnit):

    def move(self, x: int, y: int) -> None:
        self.x, self.y = x, y
        print(f"Wizard teleported to ({self.x}, {self.y})")

    def display(self) -> None:
        print(f"Wizard [xp={self.experience_points}, hp={self.hit_points}] at ({self.x},{self.y})")

    def attack(self, target: CombatUnit) -> None:
        print("Wizard casts a spell!")
        target.take_damage(12)