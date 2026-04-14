import pytest
from implementation.weapon.bow import Bow
from implementation.weapon.staff import Staff
from implementation.weapon.two_hand_sword import TwoHandSword
from constants.weapon_constants import WeaponConstants


@pytest.mark.parametrize("weapon_class, coeff", [
    (Bow, WeaponConstants.BowArmorPenCoefficient),
    (Staff, WeaponConstants.StaffArmorPenCoefficient),
    (TwoHandSword, WeaponConstants.TwoHandSwordArmorPenCoefficient),
])
def test_armor_penetration(weapon_class, coeff):
    weapon = weapon_class()
    assert weapon.armor_penetration() == weapon.level * coeff


def test_weapon_level_up():
    weapon = Bow()
    initial_damage = weapon.damage

    weapon.level_up()

    assert weapon.level == 2
    assert weapon.damage == initial_damage + WeaponConstants.DamagePerLevel