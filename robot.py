from abc import ABC, abstractmethod

class InsufficientBatteryError(Exception):
    def __init__(self, robot_name, battery_required, battery_available):
        self.robot_name = robot_name
        self.battery_required = battery_required
        self.battery_available = battery_available

    def __str__(self):
        return f"{self.robot_name} needs {self.battery_required}% battery for this task but only has {self.battery_available}%."

class Robot(ABC):
    manufacturer = "RoboCorp Inc."
    population = 0

    def __init__(self, name, battery=100):
        self.name = name
        self.battery = battery
        Robot.population += 1

    @classmethod
    def from_config(cls, config):
        return cls(**config)

    @property
    def battery(self):
        return self._battery

    @battery.setter
    def battery(self, value):
        if value < 0:
            self._battery = 0
        elif value > 100:
            self._battery = 100
        else:
            self._battery = value

    def use_battery(self, amount):
        if self.battery < amount:
            raise InsufficientBatteryError(self.name, amount, self.battery)
        self.battery -= amount

    def __str__(self):
        return f"{self.name} ({self.battery}% battery)"

    def __repr__(self):
        return f"{self.__class__.__name__}(name='{self.name}', battery={self.battery})"

    @abstractmethod
    def perform_task(self):
        pass