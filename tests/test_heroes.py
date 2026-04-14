import pytest
from implementation.hero.warrior import Warrior
from implementation.hero.mage import Mage
from implementation.hero.hunter import Hunter
from constants.hero_constants import HeroConstants
from unittest.mock import Mock


@pytest.fixture
def warrior():
    return Warrior()


def test_hero_initial_values(warrior):
    assert warrior.level == HeroConstants.InitialLevel
    assert warrior.health == HeroConstants.InitialMaxHealth
    assert warrior.max_health == HeroConstants.InitialMaxHealth
    assert warrior.armor == HeroConstants.InitialArmor
    assert warrior.experience == HeroConstants.InitialExperience


@pytest.mark.parametrize("damage", [10, 50, 0])
def test_take_hit_reduces_health(warrior, damage):
    initial_health = warrior.health
    warrior.take_hit(damage)
    assert warrior.health == initial_health - (damage - warrior.armor)


def test_take_hit_negative_damage(warrior):
    initial_health = warrior.health
    warrior.take_hit(-10)
    # behavior: increases health (same as C#)
    assert warrior.health > initial_health


def test_gain_experience_levels_up(warrior):
    warrior.gain_experience(150)
    assert warrior.level == 2
    assert warrior.experience == 50  # modulo


def test_heal_not_exceed_max(warrior):
    warrior.health = 50
    warrior.heal()
    assert warrior.health <= warrior.max_health


def test_is_dead(warrior):
    warrior.health = 0
    assert warrior.is_dead() is True


def test_is_not_dead(warrior):
    warrior.health = 10
    assert warrior.is_dead() is False