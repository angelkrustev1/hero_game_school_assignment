from .base_hero import BaseHero
from constants.hero_constants import HeroConstants
from implementation.weapon.bow import Bow

class Hunter(BaseHero):

    def __init__(self):
        super().__init__(Bow())

    def level_up(self):
        self.level += 1
        self.armor += HeroConstants.HunterArmorPerLevel
        self.max_health += HeroConstants.HunterMaxHealthPerLevel
        self.health = self.max_health
        self.weapon.level_up()