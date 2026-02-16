from __future__ import annotations

from typing import List
from .combat_unit import CombatUnit



class Group(CombatUnit):

    def __init__(self):
        super().__init__()  # Call CombatUnit constructor
        self.members: List[CombatUnit] = []

    # Add unit to group
    def add(self, unit: CombatUnit) -> None:
        self.members.append(unit)

    # Remove unit from group
    def remove(self, unit: CombatUnit) -> None:
        self.members.remove(unit)

    # Move ALL units in group
    def move(self, x: int, y: int) -> None:
        for unit in self.members:
            unit.move(x, y)

    # Display ALL units
    def display(self) -> None:
        for unit in self.members:
            unit.display()

    # All units attack target
    def attack(self, target: CombatUnit) -> None:
        for unit in self.members:
            unit.attack(target)