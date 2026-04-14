from combat_processor import CombatProcessor
from unittest.mock import Mock


def test_fight_hero_kills_monster():
    hero = Mock()
    monster = Mock()

    hero.hit.return_value = 50
    monster.is_dead.return_value = True
    monster.experience.return_value = 20

    processor = CombatProcessor(hero)
    processor.fight(monster)

    hero.gain_experience.assert_called_once_with(20)
    assert len(processor.logger) > 0


def test_fight_monster_hits_back():
    hero = Mock()
    monster = Mock()

    hero.hit.return_value = 10
    monster.is_dead.side_effect = [False, True]
    monster.hit.return_value = 5
    hero.is_dead.return_value = False

    processor = CombatProcessor(hero)
    processor.fight(monster)

    monster.hit.assert_called()


def test_hero_dies_after_3_heals():
    hero = Mock()
    monster = Mock()

    hero.hit.return_value = 1
    monster.is_dead.return_value = False
    monster.hit.return_value = 100

    hero.is_dead.return_value = True

    processor = CombatProcessor(hero)

    processor.fight(monster)

    assert any("dies on level" in log for log in processor.logger)
