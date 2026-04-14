class CombatProcessor:

    def __init__(self, hero):
        self.hero = hero
        self.logger = []
        self.fights = 0
        self.heals_used = 0

    def fight(self, monster):
        self.fights += 1

        damage_done = self.hero.hit(monster)
        self.logger.append(
            f"The {type(self.hero).__name__} hits the {type(monster).__name__} dealing {damage_done} damage."
        )

        if monster.is_dead():
            self.hero.gain_experience(monster.experience())
            self.logger.append(
                f"The monster dies. ({monster.experience()} XP gained.)"
            )
            return

        monster_damage = monster.hit(self.hero)
        self.logger.append(
            f"The {type(monster).__name__} hits the {type(self.hero).__name__} dealing {monster_damage} damage."
        )

        if self.hero.is_dead():
            self.hero.heal()
            self.heals_used += 1

            if self.heals_used > 3:
                self.logger.append(
                    f"The hero dies on level {self.hero.level} after {self.fights} fights."
                )
                return

            self.logger.append(
                "The hero has taken fatal damage but healed just in time."
            )

        self.fight(monster)
