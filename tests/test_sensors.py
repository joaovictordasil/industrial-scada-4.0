
import pytest

from simulation.sensors import IndustrialSensor


@pytest.mark.parametrize(
    "tag, name, unit, minimum, maximum",
    [
        ("TT-101", "Temperature", "°C", 20, 80),
        ("LT-101", "Level", "%", 0, 100),
        ("PT-101", "Pressure", "bar", 0, 5),
        ("FT-101", "Flow", "L/min", 0, 30),
    ],
)
def test_sensor_reading_range(
    tag, name, unit, minimum, maximum
):
    sensor = IndustrialSensor(
        tag, name, unit, minimum, maximum
    )

    for _ in range(100):
        value = sensor.read()

        assert minimum <= value <= maximum
