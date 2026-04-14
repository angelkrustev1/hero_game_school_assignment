from constants.weapon_constants import WeaponConstants

class BaseWeapon:

    def __init__(self):
        self.damage = WeaponConstants.InitialDamage
        self.level = WeaponConstants.InitialLevel

    def level_up(self):
        self.level += 1
        self.damage += WeaponConstants.DamagePerLevel

    def armor_penetration(self):
        raise NotImplementedError