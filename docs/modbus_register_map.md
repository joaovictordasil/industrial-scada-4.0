
# Modbus TCP Register Map

## Project

Industrial SCADA 4.0

This document describes the Modbus TCP communication
settings and register mapping for the simulated
industrial instrumentation system.

## Communication Settings

- Protocol: Modbus TCP
- Host: 127.0.0.1
- Port: 5020
- Device ID: 1
- Function Code: 04 (Read Input Registers)
- Data Type: UINT16
- Scale Factor: 100
- Sensor Update Interval: 2 seconds
- Client Polling Interval: 2 seconds
- PyModbus Version: 3.16.3

## Industrial Sensors

| Address | Tag | Description | Unit | Range |
| --- | --- | --- | --- | --- |
| 0 | TT-101 | Temperature | °C | 20-80 |
| 1 | LT-101 | Level | % | 0-100 |
| 2 | PT-101 | Pressure | bar | 0-5 |
| 3 | FT-101 | Flow | L/min | 0-30 |

All addresses use zero-based addressing.

## Register Configuration

The server uses the PyModbus simulation interface:

- SimDevice
- SimData
- DataType.UINT16
- register_action callback

The current implementation uses shared registers
configured as read-only.

Sensor values are updated every two seconds and
provided to the Modbus client through Function Code 04.

## Data Conversion

Modbus registers store unsigned integer values.

To preserve two decimal places, the engineering
values are multiplied by a scale factor of 100.

Raw Value = round(Engineering Value * 100)

Engineering Value = Raw Value / 100

## Conversion Examples

| Sensor | Engineering Value | Raw Register Value |
| --- | --- | --- |
| TT-101 | 25.50 °C | 2550 |
| LT-101 | 75.25 % | 7525 |
| PT-101 | 3.45 bar | 345 |
| FT-101 | 12.80 L/min | 1280 |

## System Architecture

Industrial Sensors
    |
    v
Python Sensor Simulation
    |
    v
Modbus TCP Server
    |
    v
Modbus TCP Communication
    |
    v
Modbus TCP Client

Future integration:

- Node-RED
- SCADA Dashboard
- Industrial Alarms
- Data Historian

## Running the Server

From the project root directory, run:

    python -m plc.modbus_server

## Running the Client

Keep the server running and open another terminal:

    python -m plc.modbus_client

## Communication Validation

The following features were manually validated:

- TCP connection on port 5020
- Modbus Function Code 04
- Reading four consecutive registers
- Sensor data conversion
- Continuous sensor updates
- Client monitoring

## Automated Tests

Run the sensor test suite:

    python -m pytest -v

Latest test results:

- Total tests: 4
- Passed: 4
- Failed: 0
- Success rate: 100%

The automated tests validate sensor reading ranges.
Automated Modbus integration tests are planned
for a future development stage.

## Development Status

- [x] Industrial sensor simulation
- [x] Modbus TCP server
- [x] Modbus TCP client
- [x] Manual communication validation
- [x] Sensor automated tests
- [ ] Automated Modbus integration tests
- [ ] Node-RED integration
- [ ] SCADA dashboard
- [ ] Industrial alarms
- [ ] Historical data storage
