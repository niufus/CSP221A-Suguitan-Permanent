from robot import Robot

class DeliveryRobot(Robot):
    def __init__(self, name, battery=100, cargo_capacity_kg=20):
        super().__init__(name, battery)
        self.cargo_capacity_kg = cargo_capacity_kg

    def perform_task(self):
        """Dispatches package deliveries with a specific battery cost."""
        print(f"{self.name} is delivering cargo (Capacity: {self.cargo_capacity_kg}kg).")
        self.battery -= 15


class SecurityRobot(Robot):
    def __init__(self, name, battery=100, patrol_zone="Zone A"):
        super().__init__(name, battery)
        self.patrol_zone = patrol_zone

    def perform_task(self):
        """Patrols designated zone with a specific battery cost."""
        print(f"{self.name} is scanning and patrolling {self.patrol_zone}.")
        self.battery -= 20