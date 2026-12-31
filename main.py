import robot
from memory import make_map


def check_sensors():
    robot.timer(0, 500)
    while not robot.expired(0):
        ir = robot.scan()
        robot.log("front", ir[2])
        print(robot.time_ms(), ir, robot.encoders(), robot.gyro())
        robot.sleep_ms(50)


def explore():
    cells = make_map()
    cells[0] = 1  # Отметили стартовую клетку.
    robot.save(cells)
    # Здесь добавьте объезд. Проверяйте robot.phase() внутри цикла.
    # Вернитесь на старт до выхода из этой функции.


def race():
    cells = robot.load()
    if not cells:
        print("No map")
        return
    print("Map size", len(cells), "start", cells[0])
    # Здесь добавьте движение по сохранённой карте.


phase = robot.phase()
print("Phase", phase, "attempt", robot.attempt())
try:
    if phase == "practice":
        check_sensors()
    elif phase == "explore":
        explore()
    elif phase == "race":
        race()
finally:
    robot.stop()
