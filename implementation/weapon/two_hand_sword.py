from .base_weapon import BaseWeapon
from constants.weapon_constants import WeaponConstants

class TwoHandSword(BaseWeapon):

    def armor_penetration(self):
        return self.level * WeaponConstants.TwoHandSwordArmorPenCoefficient