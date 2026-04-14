from constants.hero_constants import HeroConstants

class BaseHero:

    def __init__(self, weapon):
        self.level = HeroConstants.InitialLevel
        self.experience = HeroConstants.InitialExperience
        self.max_health = HeroConstants.InitialMaxHealth
        self.health = HeroConstants.InitialMaxHealth
        self.armor = HeroConstants.InitialArmor
        self.weapon = weapon

    def take_hit(self, damage):
        final_damage = damage - self.armor
        self.health -= final_damage
        return final_damage

    def hit(self, monster):
        return monster.take_hit(self.weapon)

    def gain_experience(self, xp):
        self.experience += xp

        if self.experience >= HeroConstants.MaximumExperience:
            self.experience %= HeroConstants.MaximumExperience
            self.level_up()

    def heal(self):
        heal_value = self.health + self.level * HeroConstants.HealPerLevel
        self.health = min(heal_value, self.max_health)

    def is_dead(self):
        return self.health <= 0

    def level_up(self):
        raise NotImplementedError