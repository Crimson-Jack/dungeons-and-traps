import pytest

from src.enums.weapon_type import WeaponType
from src.level_start_state import LevelStartState


def create_level_start_state() -> LevelStartState:
    return LevelStartState(
        score=500,
        weapon_type=WeaponType.BOW,
        collected_weapons=(WeaponType.SWORD, WeaponType.BOW),
        number_of_arrows=10,
        number_of_explosions=2,
        sword_energy=60,
    )


class TestLevelStartState:
    def test_keeps_given_values(self):
        level_start_state = create_level_start_state()

        assert level_start_state.score == 500
        assert level_start_state.weapon_type == WeaponType.BOW
        assert level_start_state.collected_weapons == (WeaponType.SWORD, WeaponType.BOW)
        assert level_start_state.number_of_arrows == 10
        assert level_start_state.number_of_explosions == 2
        assert level_start_state.sword_energy == 60

    def test_values_cannot_be_changed(self):
        level_start_state = create_level_start_state()

        with pytest.raises(AttributeError):
            level_start_state.score = 0
