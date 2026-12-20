from attrs import define
import model.protocols as proto
from mathematics.vector import Vector2


@define
class Robot(proto.Robot):
    _position: Vector2
    _velocity: Vector2 = Vector2.zero()
    _borders = Vector2(100, 1000)

    @property
    def position(self) -> Vector2:
        return self._position

    @property
    def velocity(self) -> Vector2:
        return self._velocity

    @property
    def borders(self) -> Vector2:
        return self._borders

    def update(self, dt: float) -> None:
        self._position += self.velocity * dt

        if self._position.x > self.borders.r:
            self._velocity = self._velocity.with_x(-self._velocity.x)

        if self._position.x < self.borders.l:
            self._velocity = self._velocity.with_x(-self._velocity.x)