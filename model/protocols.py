from abc import ABC, ABCMeta, abstractmethod

from mathematics.vector import Vector2


class Robot(ABC):
    @property
    @abstractmethod
    def position(self) -> Vector2:
        ...

    @property
    @abstractmethod
    def velocity(self) -> Vector2:
        ...

    @property
    @abstractmethod
    def borders(self) -> Vector2:
        ...

    def update(self, dt: float) -> None:
        ...