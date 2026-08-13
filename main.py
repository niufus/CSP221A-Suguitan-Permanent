from subclasses import DeliveryRobot, SecurityRobot
from robot import InsufficientBatteryError

def fleet_report(robots):
    for robot in robots:
        print(str(robot))

def execute_task(robot):
    try:
        robot.perform_task()
    except InsufficientBatteryError as e:
        print(f"Task Failed: {e}")
    else:
        print(f"Task Succeeded: {robot.name} finished successfully.")
    finally:
        print(f"Update: {robot.name} now has {robot.battery}% battery.\n")

if __name__ == "__main__":
    bot1 = DeliveryRobot(name="Courier-1", battery=85, cargo_capacity_kg=15)
    bot2 = SecurityRobot(name="Sentinel-A", battery=15, patrol_zone="North Gate")

    execute_task(bot1)
    execute_task(bot2)

    print("Final Fleet Report:")
    fleet_report([bot1, bot2])