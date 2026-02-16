from __future__ import annotations

from typing import List

from .combat_unit import CombatUnit
from .group import Group
from .spy import Spy
from .warrior import Warrior
from .wizard import Wizard



class Commander:

    def __init__(self):
        
        self.units: List[CombatUnit] = []

    def create_warrior(self) -> Warrior:
        w = Warrior()
        self.units.append(w)
        return w

    def create_spy(self) -> Spy:
        s = Spy()
        self.units.append(s)
        return s

    def create_wizard(self) -> Wizard:
        w = Wizard()
        self.units.append(w)
        return w

    def create_group(self) -> Group:
        g = Group()
        self.units.append(g)
        return g
    
    

