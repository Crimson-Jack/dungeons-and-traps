import pygame
import pytest

from src.bonus_record import BonusRecord
from src.collectable_record import CollectableRecord
from src.panels.summary_collectables_page import SummaryCollectablesPage


# SummaryCollectablesPage loads its fonts in the constructor, so Pygame must be initialized around every test.
@pytest.fixture(autouse=True)
def pygame_display(monkeypatch):
    monkeypatch.setenv('SDL_VIDEODRIVER', 'dummy')
    pygame.init()
    yield
    pygame.quit()


def create_records(diamonds_placed: int, keys_placed: int,
                   bonuses_awarded: int) -> tuple[CollectableRecord, CollectableRecord, BonusRecord]:
    diamond_record = CollectableRecord()
    key_record = CollectableRecord()
    bonus_record = BonusRecord()
    for _ in range(diamonds_placed):
        diamond_record.record_placed()
    for _ in range(keys_placed):
        key_record.record_placed()
    for _ in range(bonuses_awarded):
        bonus_record.record_award(100)
    return diamond_record, key_record, bonus_record


class TestCreatePages:
    def test_without_diamonds_keys_and_bonus_creates_no_page(self):
        assert SummaryCollectablesPage.create_pages(*create_records(0, 0, 0)) == []

    @pytest.mark.parametrize('diamonds_placed, keys_placed, bonuses_awarded', [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
    ], ids=['only_diamond', 'only_key', 'only_bonus'])
    def test_any_diamond_key_or_bonus_creates_one_page(self, diamonds_placed, keys_placed, bonuses_awarded):
        diamond_record, key_record, bonus_record = create_records(diamonds_placed, keys_placed, bonuses_awarded)

        pages = SummaryCollectablesPage.create_pages(diamond_record, key_record, bonus_record)

        assert len(pages) == 1
        assert pages[0].diamond_record is diamond_record
        assert pages[0].key_record is key_record
        assert pages[0].bonus_record is bonus_record
