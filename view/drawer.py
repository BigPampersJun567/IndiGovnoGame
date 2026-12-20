from pathlib import Path

import arcade as arc
from attrs import define

from mathematics.vector import Vector2Int
from model.protocols import Robot
from view.color import Color
# from view.sprite import Sprite
# from view.sprites_pool import SpritesPool

SPRITES_FOLDER = Path("data") / "sprites"

BACKGROUND = Color(19, 31, 50)
ROBOT_COLOR = Color(207, 216, 227)
ROBOT_SIZE = (40, 60)


@define
class Drawer:
    # @classmethod
    # def make(cls, screen_shape: Vector2Int, bullets: Bullets) -> "Drawer":
    #     pool = SpritesPool()
    #     return Drawer(screen_shape, pool, BulletsDrawer.make(bullets, pool))

    _screen_shape: Vector2Int
    # _pool: SpritesPool
    def draw(self, robot: Robot) -> None:
        self._draw_background()
        self._draw_robot(robot)

    def _draw_robot(self, robot: Robot):
        arc.draw_rect_filled(arc.rect.XYWH(*robot.position.tuple, *ROBOT_SIZE), ROBOT_COLOR)

    def _draw_background(self) -> None:
        rectangle = arc.rect.LBWH(0, 0, *self._screen_shape.tuple)
        arc.draw_rect_filled(rectangle, BACKGROUND)
