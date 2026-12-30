import robot
from memory import make_map

phase = robot.phase()
print("phase", phase, "attempt", robot.attempt())
if phase == "explore":
    cells = make_map()
    cells[0] = 1
    robot.save(cells)
elif phase == "race":
    cells = robot.load()
    print("map", len(cells), cells[0])
else:
    print("practice")
robot.timer(0, 200)
while not robot.expired(0):
    print(robot.time_ms(), robot.encoders(), robot.gyro())
    robot.sleep_ms(50)
robot.stop()
