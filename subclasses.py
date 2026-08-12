from robot import Robot

class DeliveryRobot(Robot):
    def __init__(self, name, battery=100, cargo_capacity_kg=20):
        super().__init__(name, battery)
        self.cargo_capacity_kg = cargo_capacity_kg

    def perform_task(self):
        print(f"{self.name} is delivering cargo (Capacity: {self.cargo_capacity_kg}kg).")
        self.use_battery(15)

class SecurityRobot(Robot):
    def __init__(self, name, battery=100, patrol_zone="Zone A"):
        super().__init__(name, battery)
        self.patrol_zone = patrol_zone

    def perform_task(self):
        print(f"{self.name} is scanning and patrolling {self.patrol_zone}.")
        self.use_battery(20)