from .base_monster import BaseMonster
from constants.monster_constants import MonsterConstants

class GiantWorm(BaseMonster):

    def damage(self):
        return self.level * MonsterConstants.GiantWormDamagePerLevel

    def experience(self):
        return self.level * MonsterConstants.GiantWormXpPerLevel

    def armor(self):
        return self.level * MonsterConstants.GiantWormArmorPerLevel