import pygame

from src.sprite_helper import SpriteHelper


class YouWinStoryPage:
    """Story told in slides after the player wins the game, shown one slide at a time."""

    # Source images are 320px x 192px, the final image size is 960px x 576px
    IMAGE_SIZE = 960, 576

    def __init__(self, screen: pygame.Surface) -> None:
        """
        Load the story slide images, center them on the screen and start from the first slide.

        :param screen: main display surface
        """
        self.screen = screen
        self.background_images = SpriteHelper.get_you_win_story_page_images(self.IMAGE_SIZE)
        self.image_position = (
            (self.screen.get_width() - self.IMAGE_SIZE[0]) // 2,
            (self.screen.get_height() - self.IMAGE_SIZE[1]) // 2,
        )
        self.slide_index = 0

    @property
    def is_last_slide(self) -> bool:
        """True when the current slide is the last one of the story."""
        return self.slide_index == len(self.background_images) - 1

    def show_next_slide(self) -> None:
        """
        Move to the next slide; the last slide stays on screen.
        """
        if not self.is_last_slide:
            self.slide_index += 1

    def draw(self) -> None:
        """
        Draw the current slide image.
        """
        self.screen.blit(self.background_images[self.slide_index], self.image_position)
