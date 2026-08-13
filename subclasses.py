import logging
import functools
from robot import Robot

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def log_action(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        logging.info(f"Calling {func.__name__} for {self.name}...")
        result = func(self, *args, **kwargs)
        logging.info(f"Finished {func.__name__} for {self.name}.")
        return result
    return wrapper

class DeliveryRobot(Robot):
    def __init__(self, name, battery=100, cargo_capacity_kg=20):
        super().__init__(name, battery)
        self.cargo_capacity_kg = cargo_capacity_kg

    @log_action
    def perform_task(self):
        print(f"{self.name} is delivering cargo (Capacity: {self.cargo_capacity_kg}kg).")
        self.use_battery(15)

class SecurityRobot(Robot):
    def __init__(self, name, battery=100, patrol_zone="Zone A"):
        super().__init__(name, battery)
        self.patrol_zone = patrol_zone

    @log_action
    def perform_task(self):
        print(f"{self.name} is scanning and patrolling {self.patrol_zone}.")
        self.use_battery(20)