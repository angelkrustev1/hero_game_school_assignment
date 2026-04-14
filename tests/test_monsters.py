import pytest
from implementation.monster.giant_worm import GiantWorm
from implementation.monster.medusa import MedusaTheGorgon
from constants.monster_constants import MonsterConstants
from unittest.mock import Mock


@pytest.mark.parametrize("monster_class", [GiantWorm, MedusaTheGorgon])
def test_monster_initial_health(monster_class):
    monster = monster_class(2)
    assert monster.health == 2 * MonsterConstants.MaxHealthPerLevel


def test_monster_take_hit():
    monster = GiantWorm(1)

    mock_weapon = Mock()
    mock_weapon.damage = 20
    mock_weapon.armor_penetration.return_value = 5

    initial_health = monster.health

    monster.take_hit(mock_weapon)

    assert monster.health < initial_health


def test_monster_is_dead():
    monster = GiantWorm(1)
    monster.health = 0
    assert monster.is_dead() is True