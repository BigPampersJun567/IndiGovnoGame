from attrs import frozen
import arcade as arc

from mathematics.vector import Vector2
from model.protocols import Robot
from view.window import Window


@frozen
class RobotDirectionInputer:
    @classmethod
    def make(cls, window: Window, robot: Robot) -> RobotDirectionInputer:
        self = cls(window, robot)
        window.update_started.subscribe(self._update)
        return self

    _window: Window
    _robot: Robot

    def _update(self, _: float) -> None:
        is_w_pressed = arc.key.W in self._window.pressed_keys
        is_a_pressed = arc.key.A in self._window.pressed_keys
        is_s_pressed = arc.key.S in self._window.pressed_keys
        is_d_pressed = arc.key.D in self._window.pressed_keys

        x = is_d_pressed - is_a_pressed
        y = is_w_pressed - is_s_pressed

        direction = Vector2(x, y)
        if direction:
            direction = direction.normalized

        self._robot.set_movement_direction(direction)