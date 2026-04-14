from .base_hero import BaseHero
from constants.hero_constants import HeroConstants
from implementation.weapon.two_hand_sword import TwoHandSword

class Warrior(BaseHero):

    def __init__(self):
        super().__init__(TwoHandSword())

    def level_up(self):
        self.level += 1
        self.armor += HeroConstants.WarriorArmorPerLevel
        self.max_health += HeroConstants.WarriorMaxHealthPerLevel
        self.health = self.max_health
        self.weapon.level_up()