from src.enums.weapon_type import WeaponType


class LevelStartState:
    """Score, weapons and ammunition of the player when the level started; restored when the level is restarted."""

    def __init__(self, score: int, weapon_type: WeaponType, collected_weapons: tuple[WeaponType, ...],
                 number_of_arrows: int, number_of_explosions: int, sword_energy: int) -> None:
        """
        Store the state of the player at the start of the level.

        :param score: score at the start of the level
        :param weapon_type: weapon selected at the start of the level
        :param collected_weapons: weapons collected before the level; a tuple, so it cannot be changed later
        :param number_of_arrows: arrows left at the start of the level
        :param number_of_explosions: explosions left at the start of the level
        :param sword_energy: sword energy at the start of the level
        """
        self._score = score
        self._weapon_type = weapon_type
        self._collected_weapons = collected_weapons
        self._number_of_arrows = number_of_arrows
        self._number_of_explosions = number_of_explosions
        self._sword_energy = sword_energy

    @property
    def score(self) -> int:
        """Score at the start of the level."""
        return self._score

    @property
    def weapon_type(self) -> WeaponType:
        """Weapon selected at the start of the level."""
        return self._weapon_type

    @property
    def collected_weapons(self) -> tuple[WeaponType, ...]:
        """Weapons collected before the level."""
        return self._collected_weapons

    @property
    def number_of_arrows(self) -> int:
        """Arrows left at the start of the level."""
        return self._number_of_arrows

    @property
    def number_of_explosions(self) -> int:
        """Explosions left at the start of the level."""
        return self._number_of_explosions

    @property
    def sword_energy(self) -> int:
        """Sword energy at the start of the level."""
        return self._sword_energy
