from .base_hero import BaseHero
from constants.hero_constants import HeroConstants
from implementation.weapon.staff import Staff

class Mage(BaseHero):

    def __init__(self):
        super().__init__(Staff())

    def level_up(self):
        self.level += 1
        self.armor += HeroConstants.MageArmorPerLevel
        self.max_health += HeroConstants.MageMaxHealthPerLevel
        self.health = self.max_health
        self.weapon.level_up()