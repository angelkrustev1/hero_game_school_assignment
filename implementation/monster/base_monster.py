from constants.monster_constants import MonsterConstants

class BaseMonster:

    def __init__(self, level):
        self.level = level
        self.health = MonsterConstants.MaxHealthPerLevel * level

    def hit(self, hero):
        return hero.take_hit(self.damage())

    def take_hit(self, weapon):
        final_damage = weapon.damage + weapon.armor_penetration() - self.armor()
        self.health -= final_damage
        return final_damage

    def is_dead(self):
        return self.health <= 0

    def damage(self):
        raise NotImplementedError

    def experience(self):
        raise NotImplementedError

    def armor(self):
        raise NotImplementedError