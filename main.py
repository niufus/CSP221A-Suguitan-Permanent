from subclasses import DeliveryRobot, SecurityRobot

def fleet_report(robots):
    for robot in robots:
        print(str(robot))

if __name__ == "__main__":
    fleet = [
        DeliveryRobot(name="Courier-1", battery=85, cargo_capacity_kg=15),
        SecurityRobot(name="Sentinel-A", battery=100, patrol_zone="North Gate")
    ]
    fleet_report(fleet)