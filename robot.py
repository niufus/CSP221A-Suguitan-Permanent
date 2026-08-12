from abc import ABC, abstractmethod

class Robot(ABC):
    manufacturer = "RoboCorp Inc."
    population = 0

    def __init__(self, name, battery=100):
        self.name = name
        self.battery = battery
        
        Robot.population += 1

    @property
    def battery(self):
        return self._battery

    @battery.setter
    def battery(self, value):
        """Clamps the battery value between 0 and 100."""
        if value < 0:
            self._battery = 0
        elif value > 100:
            self._battery = 100
        else:
            self._battery = value

    def __str__(self):
        """Returns a human-readable string representation."""
        return f"{self.name} ({self.battery}% battery)"

    def __repr__(self):
        """Returns an unambiguous, developer-facing representation."""
        return f"{self.__class__.__name__}(name='{self.name}', battery={self.battery})"

    @abstractmethod
    def perform_task(self):
        """Abstract method that must be implemented by all subclasses."""
        pass