
import asyncio
import logging

from pymodbus.simulator import SimData, SimDevice, DataType
from pymodbus.server import StartAsyncTcpServer

from simulation.sensors import IndustrialSensor


# Modbus TCP communication settings
HOST = "127.0.0.1"
PORT = 5020
DEVICE_ID = 1
SCALE_FACTOR = 100
UPDATE_INTERVAL = 2


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# Industrial sensors
sensors = [
    IndustrialSensor("TT-101", "Temperature", "°C", 20, 80),
    IndustrialSensor("LT-101", "Level", "%", 0, 100),
    IndustrialSensor("PT-101", "Pressure", "bar", 0, 5),
    IndustrialSensor("FT-101", "Flow", "L/min", 0, 30),
]


# Current sensor register values
register_values = [0] * 4


# Modbus register access callback
async def register_action(
    function_code,
    start_address,
    address,
    count,
    current_registers,
    set_values
):

    if function_code == 4 and set_values is None:

        for index, value in enumerate(register_values):

            position = index - start_address

            if 0 <= position < len(current_registers):
                current_registers[position] = value

        logging.info(
            "Modbus FC04 | Address: %s | Count: %s | Values: %s",
            address,
            count,
            register_values
        )

    return None


# Modbus device configuration
device = SimDevice(
    id=DEVICE_ID,
    simdata=[
        SimData(
            address=0,
            count=4,
            values=0,
            datatype=DataType.UINT16,
            readonly=True
        )
    ],
    action=register_action
)


# Continuous sensor simulation
async def update_registers():

    while True:

        register_values[:] = [
            round(sensor.read() * SCALE_FACTOR)
            for sensor in sensors
        ]

        logging.info(
            "Generated values: %s",
            register_values
        )

        logging.info(
            "TT-101: %.2f °C | "
            "LT-101: %.2f %% | "
            "PT-101: %.2f bar | "
            "FT-101: %.2f L/min",
            register_values[0] / SCALE_FACTOR,
            register_values[1] / SCALE_FACTOR,
            register_values[2] / SCALE_FACTOR,
            register_values[3] / SCALE_FACTOR,
        )

        await asyncio.sleep(UPDATE_INTERVAL)


# Main application
async def main():

    logging.info("INDUSTRIAL SCADA 4.0")

    logging.info(
        "Starting Modbus TCP Server at %s:%s",
        HOST,
        PORT
    )

    await asyncio.gather(
        update_registers(),
        StartAsyncTcpServer(
            context=device,
            address=(HOST, PORT)
        )
    )


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        logging.info("Modbus TCP Server stopped.")
