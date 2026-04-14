from .base_weapon import BaseWeapon
from constants.weapon_constants import WeaponConstants

class Staff(BaseWeapon):

    def armor_penetration(self):
        return self.level * WeaponConstants.StaffArmorPenCoefficient