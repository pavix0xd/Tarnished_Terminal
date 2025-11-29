from dataclasses import dataclass
from pathlib import Path
from typing import List
from save_finder import find_elden_ring_save

@dataclass
class CharacterStats:
    name: str
    level: int
    runes: int
    location: str
    bosses_killed: int

class SaveManager:
    def __init__(self):
        self.save_path = find_elden_ring_save()
        self.is_mock_data = self.save_path is None

    def get_status(self) -> CharacterStats:
        if self.is_mock_data:
            return self._generate_mock_data()
        else:
            return self._parse_real_save()

    def _generate_mock_data(self) -> CharacterStats:
        """Returns fake data for development/testing on Mac."""
        return CharacterStats(
            name="LetMeSoloHer (Dev)",
            level=150,
            runes=42069,
            location="Leyndell, Royal Capital",
            bosses_killed=12
        )

    def _parse_real_save(self) -> CharacterStats:
        """
        Placeholder for the binary parsing logic.
        For now, returns generic data even if file exists 
        (until we implement the binary reader).
        """
        return CharacterStats(
            name="Tarnished (Real)",
            level=1,
            runes=0,
            location="Limgrave",
            bosses_killed=0
        )