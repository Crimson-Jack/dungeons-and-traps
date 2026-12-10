import pygame
import pytest

from src.enemy_kill_record import EnemyKillRecord
from src.enums.enemy_type import EnemyType
from src.panels.summary_enemies_page import SummaryEnemiesPage


# SummaryEnemiesPage converts its icons in the constructor, so a display mode must be set around every test.
@pytest.fixture(autouse=True)
def pygame_display(monkeypatch):
    monkeypatch.setenv('SDL_VIDEODRIVER', 'dummy')
    pygame.init()
    pygame.display.set_mode((1, 1))
    yield
    pygame.quit()


def create_kill_stats(number_of_spawned_enemy_types: int) -> dict[EnemyType, EnemyKillRecord]:
    kill_stats = {enemy_type: EnemyKillRecord() for enemy_type in EnemyType}
    for enemy_type in list(EnemyType)[:number_of_spawned_enemy_types]:
        kill_stats[enemy_type].record_spawn()
    return kill_stats


class TestCreatePages:
    def test_without_enemies_creates_no_page(self):
        assert SummaryEnemiesPage.create_pages(create_kill_stats(0)) == []

    def test_skips_enemy_types_that_never_appeared(self):
        pages = SummaryEnemiesPage.create_pages(create_kill_stats(2))

        assert len(pages) == 1
        assert [enemy_type for enemy_type, _ in pages[0].rows] == list(EnemyType)[:2]

    def test_full_page_of_enemy_types_creates_one_page(self):
        pages = SummaryEnemiesPage.create_pages(create_kill_stats(SummaryEnemiesPage.MAX_ROWS_PER_PAGE))

        assert [len(page.rows) for page in pages] == [SummaryEnemiesPage.MAX_ROWS_PER_PAGE]

    def test_one_enemy_type_over_full_page_creates_second_page(self):
        pages = SummaryEnemiesPage.create_pages(create_kill_stats(SummaryEnemiesPage.MAX_ROWS_PER_PAGE + 1))

        assert [len(page.rows) for page in pages] == [SummaryEnemiesPage.MAX_ROWS_PER_PAGE, 1]
