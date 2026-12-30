
import time
import logging

from pymodbus.client import ModbusTcpClient

# Modbus TCP communication settings
HOST = "127.0.0.1"
PORT = 5020
DEVICE_ID = 1
SCALE_FACTOR = 100
POLL_INTERVAL = 2

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    client = ModbusTcpClient(
        host=HOST,
        port=PORT,
        timeout=3
    )

    try:
        if not client.connect():
            logger.error("Unable to connect to Modbus server.")
            return

        logger.info("Modbus TCP Client connected.")
        logger.info("Industrial SCADA 4.0 - Monitoring started.")

        while True:
            # Read four input registers (Function Code 04)
            response = client.read_input_registers(
                address=0,
                count=4,
                device_id=DEVICE_ID
            )

            if response.isError():
                logger.error("Modbus read error: %s", response)
            else:
                # Convert raw register values to engineering units
                temperature, level, pressure, flow = [
                    value / SCALE_FACTOR
                    for value in response.registers
                ]

                logger.info(
                    "TT-101: %.2f °C | "
                    "LT-101: %.2f %% | "
                    "PT-101: %.2f bar | "
                    "FT-101: %.2f L/min",
                    temperature,
                    level,
                    pressure,
                    flow
                )

            time.sleep(POLL_INTERVAL)

    except KeyboardInterrupt:
        logger.info("Monitoring stopped by user.")

    except Exception:
        logger.exception("Communication error.")

    finally:
        client.close()
        logger.info("Modbus connection closed.")


if __name__ == "__main__":
    main()
