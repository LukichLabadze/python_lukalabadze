from __future__ import annotations
from abc import ABC, abstractmethod


# Base class for ALL combat units
class CombatUnit(ABC):

    # Constructor - runs when object is created
    def __init__(self, experience_points: int = 0, hit_points: int = 100):
        self.experience_points = experience_points
        self.hit_points = hit_points

        # Position of unit on map
        self.x = 0
        self.y = 0

    
    @abstractmethod
    def move(self, x: int, y: int) -> None:
        """Move to (x, y). Different for each unit type."""
        raise NotImplementedError

    @abstractmethod
    def display(self) -> None:
        """Display unit info."""
        raise NotImplementedError

    @abstractmethod
    def attack(self, target: "CombatUnit") -> None:
        """Attack another unit."""
        raise NotImplementedError

    
    def take_damage(self, intensity: int) -> None:
        self.hit_points -= intensity
        if self.hit_points < 0:
            self.hit_points = 0

    
    def rest(self, duration: int) -> None:
        self.hit_points += duration