# Smart LPG Monitoring System

## 1. Project Overview

The Smart LPG Monitoring System is an embedded IoT prototype designed to monitor LPG cylinder levels, detect potential gas leaks and provide real-time warnings through LEDs, a buzzer and a web dashboard.

The system uses a Raspberry Pi Pico 2 W running MicroPython. Sensor readings are processed locally and transmitted to the dashboard through a Wi-Fi connection.

## 2. Features

- Real-time LPG weight and percentage monitoring.
- Potential gas leak detection using the MQ-5 sensor.
- Low LPG warning at 20% remaining capacity.
- LED and buzzer alert system.
- Live web dashboard through Wi-Fi.
- Historical sensor readings and CSV export.
- Cooking session and consumption tracking.
- LPG consumption and refill cost calculations.
- Demo mode for testing without hardware.
- Sensor fault handling.

## 3. Hardware Components

| Component                      | Purpose                                      |
| ------------------------------ | -------------------------------------------- |
| Raspberry Pi Pico 2 W          | Main microcontroller and Wi-Fi communication |
| 10 kg load cell                | Measures applied weight                      |
| HX711                          | Amplifies and digitizes load cell signals    |
| MQ-5                           | Detects potential combustible gas presence   |
| Green LED                      | Normal operation                             |
| Yellow LED                     | Low LPG warning                              |
| Red LED                        | Potential gas leak warning                   |
| Buzzer                         | Audible warning                              |
| Resistors and connecting wires | Circuit connections                          |
| Load cell mounting platform    | Supports the measured load                   |

## 4. GPIO Pin Configuration

| Component          | GPIO |
| ------------------ | ---- |
| MQ-5 analog input  | GP26 |
| HX711 data         | GP18 |
| HX711 clock        | GP19 |
| Green LED control  | GP13 |
| Yellow LED control | GP14 |
| Red LED control    | GP12 |
| Buzzer control     | GP16 |

GPIO connections refer to signal pins, not component power supplies.

## 5. Repository Structure

    smart-lpg-monitoring-system/
    ├── firmware/
    │   ├── main.py
    │   ├── sensors.py
    │   ├── hx711.py
    │   ├── alerts.py
    │   ├── indicators.py
    │   ├── server.py
    │   ├── wifi.py
    │   ├── timebase.py
    │   └── secrets.example.py
    ├── dashboard/
    │   ├── index.html
    │   ├── script.js
    │   └── style.css
    ├── hardware/
    │   ├── calibrateloadcell.py
    │   ├── testallsensors.py
    │   ├── testledsbuzzer.py
    │   ├── testloadcell.py
    │   └── testmq5.py
    ├── tests/
    │   └── test_logic.py
    ├── mockpico.py
    └── README.md

## 6. Firmware Architecture

| File               | Responsibility                               |
| ------------------ | -------------------------------------------- |
| main.py            | Coordinates the entire embedded system       |
| sensors.py         | Collects and processes sensor readings       |
| hx711.py           | Communicates with the HX711 amplifier        |
| alerts.py          | Determines the current alert state           |
| indicators.py      | Controls LEDs and buzzer                     |
| server.py          | Provides sensor readings through an HTTP API |
| wifi.py            | Manages Wi-Fi connectivity                   |
| timebase.py        | Provides timing utilities                    |
| secrets.example.py | Example Wi-Fi credentials configuration      |

The firmware uses timer-based scheduling to minimize blocking operations and allow sensor monitoring, alert control and network communication to operate together.

## 7. System Operation

1. The Pico collects measurements from the load cell and MQ-5.
2. Raw load cell readings are converted into kilograms using calibration constants.
3. Remaining LPG percentage is calculated using a simulated capacity of 7 kg.
4. The alert controller determines the system state.
5. LEDs and the buzzer respond to the current state.
6. The Pico exposes sensor readings through an HTTP API.
7. The dashboard requests and displays the latest readings.

## 8. Alert States

| State         | Condition                          | LED    | Buzzer                 |
| ------------- | ---------------------------------- | ------ | ---------------------- |
| NORMAL        | Above 20%, no suspected leak       | Green  | Off                    |
| LOW_GAS       | At or below 20%, no suspected leak | Yellow | Every 8 seconds        |
| LEAK_DETECTED | MQ-5 voltage at or above 2.50 V    | Red    | Repeated rapid beeping |
| FAULT         | Required sensor data unavailable   | Off    | Off                    |

A potential gas leak takes priority over all other alert conditions.

Three consecutive normal MQ-5 samples are required to clear an active leak alert.

## 9. System Configuration

| Parameter                   | Value       |
| --------------------------- | ----------- |
| Simulated LPG capacity      | 7 kg        |
| Low LPG threshold           | 20%         |
| Equivalent low LPG weight   | 1.4 kg      |
| MQ-5 voltage threshold      | 2.50 V      |
| MQ-5 startup delay          | 40 seconds  |
| Sensor polling interval     | 200 ms      |
| Indicator update interval   | 20 ms       |
| Dashboard polling interval  | 2 seconds   |
| HX711 stale-reading timeout | 2.5 seconds |
| Low LPG buzzer interval     | 8 seconds   |

During the initial 40-second MQ-5 startup period, weight monitoring and Wi-Fi remain active while gas leak monitoring is temporarily unavailable.

## 10. Load Cell Calibration

The load cell is calibrated using a known reference weight.

Current calibration constants:

    TARE_RAW = -144664
    COUNTS_PER_KG = -101067.5
    EMPTY_CYLINDER_KG = 0.0
    LPG_CAPACITY_KG = 7.0

Weight calculation:

    Weight (kg) = (Raw Reading - TARE_RAW) / COUNTS_PER_KG

Remaining LPG percentage:

    LPG Percentage = (Remaining LPG / LPG Capacity) × 100

The reported LPG weight is restricted to the range of 0 to 7 kg.

Calibration can be repeated using hardware/calibrateloadcell.py if the mechanical setup changes.

## 11. Running the Firmware

Requirements:

- Raspberry Pi Pico 2 W
- MicroPython
- VS Code with MicroPico extension
- Connected hardware components

Steps:

1. Connect the Pico to the computer.
2. Configure Wi-Fi credentials in wificred.py using secrets.example.py as a reference.
3. Upload the production Python modules from firmware/ to the Pico's root directory.
4. Upload wificred.py separately.
5. Run main.py.
6. Observe sensor readings and the API address in the serial terminal.

The API address follows this format:

    http://PICO_IP/api/status

Wi-Fi credentials are excluded from the Git repository.

## 12. Running the Dashboard

From the repository root, run:

    python -m http.server 8080 --directory dashboard

Open the following address in a browser:

    http://127.0.0.1:8080/

Select Live mode and enter the Pico API address if it differs from the default.

The current default API address is:

    http://10.20.3.95/api/status

The computer and Pico must be connected to a network that permits communication between them.

The Pico's IP address may change between networks.

## 13. Dashboard Sections

### Monitor

Displays current LPG weight, remaining percentage, MQ-5 voltage, alert status and connection status.

### History

Displays historical sensor readings and supports CSV export.

### Cooking Sessions

Records session duration, starting weight, ending weight, estimated LPG consumption and associated cost.

### Costs

Displays estimated LPG value, consumption cost and refill cost using the configured LPG price.

## 14. Hardware Diagnostic Scripts

These scripts are optional and are not required during normal system operation.

| Script               | Purpose                                                |
| -------------------- | ------------------------------------------------------ |
| calibrateloadcell.py | Calculates load cell calibration constants             |
| testloadcell.py      | Displays raw load cell readings                        |
| testmq5.py           | Displays MQ-5 ADC readings and voltage                 |
| testledsbuzzer.py    | Tests physical indicators using production alert logic |
| testallsensors.py    | Displays combined sensor readings                      |

Run these scripts individually on the Pico after stopping main.py.

The production firmware dependencies must already be installed on the Pico.

## 15. Testing Without Hardware

The dashboard includes a Demo mode that simulates different monitoring conditions.

Alternatively, start the mock API:

    python mockpico.py

Select Live mode and enter:

    http://127.0.0.1:8000/api/status

Mock readings are identified as simulated data.

## 16. Software Regression Tests

Run from the repository root:

    python tests/test_logic.py

These tests verify:

- Normal and low LPG states.
- Gas leak alert priority.
- Sensor fault handling.
- Leak alert recovery.
- LED selection.
- Buzzer timing and repetition.

## 17. Hardware Verification

The integrated prototype has been tested in the laboratory.

| Test                           | Result |
| ------------------------------ | ------ |
| Load cell measurements         | Passed |
| Zero-weight detection          | Passed |
| Maximum capacity restriction   | Passed |
| MQ-5 response                  | Passed |
| Green LED                      | Passed |
| Yellow LED and periodic buzzer | Passed |
| Red LED and leak buzzer        | Passed |
| Leak alert recovery            | Passed |
| Wi-Fi connectivity             | Passed |
| Live dashboard communication   | Passed |
| Software regression tests      | Passed |

An actual reference weight of 3.75 kg produced a measured value of 3.66 kg, corresponding to a measurement error of approximately 2.4%.

Final runtime verification following software cleanup remains pending.

## 18. Limitations

- The system is an educational prototype, not a certified gas safety device.
- The MQ-5 voltage threshold indicates potential gas presence rather than a calibrated gas concentration in ppm.
- The programmed 40-second startup delay does not guarantee complete MQ-5 stabilization.
- Load cell accuracy depends on calibration and mechanical mounting.
- The 7 kg LPG capacity represents the experimental setup.
- Dashboard history is stored locally in the browser.
- Wi-Fi availability is required for live dashboard communication.
- Physical alerts operate independently of dashboard connectivity.
- External sensor output voltages must remain within the Pico's permitted input limit

# Smart LPG Monitoring System

## Project Overview

The Smart LPG Monitoring System is an embedded IoT prototype designed to monitor LPG cylinder levels, detect potential gas leaks, and provide real-time alerts through physical indicators and a web-based dashboard.

The system uses a Raspberry Pi Pico 2 W running MicroPython to collect sensor readings, process alert conditions, and communicate with the dashboard over Wi-Fi.

## Features

- Real-time LPG weight and percentage monitoring.
- Potential gas leak detection using an MQ-5 sensor.
- LED and buzzer alerts.
- Low LPG warnings at 20% remaining capacity.
- Sensor fault detection.
- Web-based monitoring dashboard.
- Historical sensor readings and CSV export.
- Daily consumption and remaining LPG predictions.
- Cooking session tracking.
- LPG consumption and refill cost calculations.
- Demo mode and mock API for testing without hardware.

## Hardware Components

- Raspberry Pi Pico 2 W
- MQ-5 gas sensor
- HX711 load cell amplifier
- 10 kg load cell
- Green, yellow and red LEDs
- Buzzer
- Resistors and connecting wires
- Load cell mounting platform

## Software Architecture

The firmware follows a modular, non-blocking architecture that separates sensor acquisition, alert processing, hardware indicators, network communication and task scheduling.

| File              | Purpose                           |
| ----------------- | --------------------------------- |
| `main.py`       | Main firmware execution           |
| `sensors.py`    | Sensor acquisition and processing |
| `hx711.py`      | Load cell amplifier communication |
| `alerts.py`     | Alert state machine               |
| `indicators.py` | LED and buzzer control            |
| `timebase.py`   | Non-blocking task scheduling      |
| `wifi.py`       | Wi-Fi connectivity                |
| `server.py`     | HTTP API server                   |

## Alert States

| State         | Description                          |
| ------------- | ------------------------------------ |
| NORMAL        | LPG above 20% with no suspected leak |
| LOW_GAS       | LPG at or below 20%                  |
| LEAK_DETECTED | Potential gas leak detected          |
| FAULT         | Required sensor data is unavailable  |

Gas leak alerts receive priority over other alert conditions.

## Dashboard

The dashboard consists of four main sections:

- **Monitor:** Current LPG level, sensor readings, alerts and consumption predictions.
- **History:** Historical sensor graphs and CSV export.
- **Cooking Sessions:** Session duration, LPG consumption and associated costs.
- **Costs:** Remaining LPG value, consumption costs and estimated refill costs.

Demo and live history are stored separately. Mock API readings are identified as simulated and excluded from live history and cooking session records.

## Running the Dashboard

From the project root, start the dashboard server:

```bash
python -m http.server 8080 --directory dashboard
```

Open the following address in a browser:

```text
http://127.0.0.1:8080/indx.html
```

## Testing Without Hardware

Start the mock Pico API in a separate terminal:

```bash
python mockpico.py
```

Select Live Pico API on the dashboard and enter:

```text
http://127.0.0.1:8000/api/status
```

Alternatively, use Demo mode to simulate normal operation, low LPG, potential gas leaks and sensor faults.

## Firmware Regression Testing

Run the following command from the project root:

```bash
python tests/test_logic.py
```

The regression tests verify alert and indicator logic without requiring physical hardware.

## Current Development Status

- [X] Modular firmware architecture
- [X] MQ-5 sensor testing
- [X] LED and buzzer testing
- [X] Alert state machine
- [X] Firmware regression tests
- [X] Dashboard implementation
- [X] Demo mode testing
- [X] Mock API integration
- [ ] Load cell troubleshooting and calibration
- [ ] Complete physical hardware integration
- [ ] Live Pico dashboard verification
- [ ] Final end-to-end testing

## Limitations

- Load cell calibration is required before accurate LPG weight measurements can be obtained.
- The dashboard currently assumes a 7 kg LPG capacity.
- Consumption predictions require sufficient historical weight readings.
- Browser-based historical data is stored locally.
- The system is an educational prototype and is not a certified gas detection or safety device.
