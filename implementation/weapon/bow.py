from .base_weapon import BaseWeapon
from constants.weapon_constants import WeaponConstants

class Bow(BaseWeapon):

    def armor_penetration(self):
        return self.level * WeaponConstants.BowArmorPenCoefficient