from __future__ import annotations
from .combat_unit import CombatUnit


class Spy(CombatUnit):

    def move(self, x: int, y: int) -> None:
        self.x, self.y = x, y
        print(f"Spy silently moved to ({self.x}, {self.y})")

    def display(self) -> None:
        print(f"Spy [xp={self.experience_points}, hp={self.hit_points}] at ({self.x},{self.y})")

    def attack(self, target: CombatUnit) -> None:
        print("Spy performs a sneak attack!")
        target.take_damage(8)  # damage value