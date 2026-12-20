from mathematics.vector import Vector2Int, Vector2
from model.robot import Robot
from view.drawer import Drawer
from view.robot_direction_inputer import RobotDirectionInputer
from view.window import Window

UPS = 60
TITLE = "Polarity"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)


def main() -> None:
    robot = Robot(Vector2.ones() * 100, Vector2(250, 0))
    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)
    window.update_started.subscribe(robot.update)
    RobotDirectionInputer.make(window, robot)
    drawer = Drawer(SCREEN_SHAPE)
    window.draw_event.subscribe(lambda: drawer.draw(robot))
    window.run()


if __name__ == '__main__':
    main()