import pygame
import pytest

from settings import Settings
from src.panels.you_win_story_page import YouWinStoryPage


NUMBER_OF_SLIDES = 6


# YouWinStoryPage converts its images in the constructor, so a display mode must be set around every test.
@pytest.fixture(autouse=True)
def pygame_display(monkeypatch):
    monkeypatch.setenv('SDL_VIDEODRIVER', 'dummy')
    pygame.init()
    pygame.display.set_mode((1, 1))
    yield
    pygame.quit()


@pytest.fixture
def screen():
    return pygame.Surface((Settings.WIDTH, Settings.HEIGHT))


class TestYouWinStoryPage:
    def test_loads_every_slide_scaled_to_final_size(self, screen):
        you_win_story_page = YouWinStoryPage(screen)

        assert len(you_win_story_page.background_images) == NUMBER_OF_SLIDES
        for background_image in you_win_story_page.background_images:
            assert background_image.get_size() == YouWinStoryPage.IMAGE_SIZE

    def test_centers_image_on_screen(self, screen):
        you_win_story_page = YouWinStoryPage(screen)

        assert you_win_story_page.image_position == (
            (Settings.WIDTH - YouWinStoryPage.IMAGE_SIZE[0]) // 2,
            (Settings.HEIGHT - YouWinStoryPage.IMAGE_SIZE[1]) // 2,
        )

    def test_starts_from_first_slide(self, screen):
        you_win_story_page = YouWinStoryPage(screen)

        assert you_win_story_page.slide_index == 0
        assert you_win_story_page.is_last_slide is False

    def test_show_next_slide_moves_to_next_slide(self, screen):
        you_win_story_page = YouWinStoryPage(screen)

        you_win_story_page.show_next_slide()

        assert you_win_story_page.slide_index == 1

    def test_reaches_last_slide_after_turning_every_slide(self, screen):
        you_win_story_page = YouWinStoryPage(screen)

        for _ in range(NUMBER_OF_SLIDES - 1):
            you_win_story_page.show_next_slide()

        assert you_win_story_page.slide_index == NUMBER_OF_SLIDES - 1
        assert you_win_story_page.is_last_slide is True

    def test_show_next_slide_on_last_slide_keeps_last_slide(self, screen):
        you_win_story_page = YouWinStoryPage(screen)
        you_win_story_page.slide_index = NUMBER_OF_SLIDES - 1

        you_win_story_page.show_next_slide()

        assert you_win_story_page.slide_index == NUMBER_OF_SLIDES - 1

    def test_draw_blits_current_slide_at_its_position(self, screen):
        you_win_story_page = YouWinStoryPage(screen)
        you_win_story_page.show_next_slide()
        screen.fill((0, 0, 0))
        you_win_story_page.background_images[0].fill((0, 255, 0))
        you_win_story_page.background_images[1].fill((255, 0, 0))

        you_win_story_page.draw()

        image_center = (you_win_story_page.image_position[0] + YouWinStoryPage.IMAGE_SIZE[0] // 2,
                        you_win_story_page.image_position[1] + YouWinStoryPage.IMAGE_SIZE[1] // 2)
        assert screen.get_at(image_center)[:3] == (255, 0, 0)
