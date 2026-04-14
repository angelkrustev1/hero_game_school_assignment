from .base_monster import BaseMonster
from constants.monster_constants import MonsterConstants

class MedusaTheGorgon(BaseMonster):

    def damage(self):
        return self.level * MonsterConstants.MedusaDamagePerLevel

    def experience(self):
        return self.level * MonsterConstants.MedusaXpPerLevel

    def armor(self):
        return self.level * MonsterConstants.MedusaArmorPerLevel