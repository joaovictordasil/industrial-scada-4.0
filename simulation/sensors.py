
import random
import time
from datetime import datetime


class IndustrialSensor:
    """Represents a simulated industrial sensor."""

    def __init__(self, tag, name, unit, min_value, max_value):
        self.tag = tag
        self.name = name
        self.unit = unit
        self.min_value = min_value
        self.max_value = max_value

    def read(self):
        """Generates a simulated sensor reading."""
        return round(
            random.uniform(self.min_value, self.max_value), 2
        )


if __name__ == "__main__":

    sensors = [
        IndustrialSensor(
            "TT-101", "Temperature", "°C", 20, 80
        ),
        IndustrialSensor(
            "LT-101", "Level", "%", 0, 100
        ),
        IndustrialSensor(
            "PT-101", "Pressure", "bar", 0, 5
        ),
        IndustrialSensor(
            "FT-101", "Flow", "L/min", 0, 30
        ),
    ]

    print("=== INDUSTRIAL SCADA 4.0 ===")
    print("Continuous Sensor Monitoring")
    print("Press CTRL+C to stop\n")

    try:
        while True:

            timestamp = datetime.now().strftime(
                "%d/%m/%Y %H:%M:%S"
            )

            print(f"\nTimestamp: {timestamp}")
            print("-" * 45)

            for sensor in sensors:
                value = sensor.read()

                print(
                    f"{sensor.tag} | "
                    f"{sensor.name}: {value} {sensor.unit}"
                )

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
