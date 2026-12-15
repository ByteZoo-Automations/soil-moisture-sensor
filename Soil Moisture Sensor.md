# Soil Moisture Sensor Zigbee Device User Manual

The Soil Moisture Sensor is a Zigbee device for soil moisture monitoring. It uses up to six capacitive probes to report the soil moisture level.

> [!NOTE]
> The files that this manual refers to are in the [Parts](./Parts), [Gerbers](./Gerbers), [Guides](./Guides), [Binaries](./Binaries) and [Integrations](./Integrations) folders of this repository. To download them all, select `Code` and then `Download ZIP` on the [repository page](https://github.com/ByteZoo-Automations/soil-moisture-sensor).

> [!WARNING]
> The Soil Moisture Sensor is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. The controller and its USB power supply are not waterproof and must stay dry. Do not let an automation water unattended on the readings of this device alone. Build and use it at your own risk.

## Bill of Materials

The Soil Moisture Sensor Zigbee Device consists of the following parts:

* 1x: Waveshare ESP32-C6-Zero (without pin headers, it is soldered flat onto the PCB using its castellated edge pads)
  * [Waveshare ESP32-C6-Zero](https://www.waveshare.com/esp32-c6-zero.htm)
  * [Waveshare ESP32-C6-Zero (Amazon)](https://www.amazon.com/Waveshare-Development-ESP32-C6FH4-Processors-Frequency/dp/B0CZKM6HVH)
* 6x: Ceramic Capacitor 100nF 50V X7R (SMD, 0805)
  * [KEMET C0805C104K5RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C104K5RACTU/411169)
* 6x: Capacitive Soil Moisture Sensor v1.2 (Operating Voltage: 3.3V-5.5V, Output Voltage: 0V-3V, Operating Current: 5mA, Power Draw: 17mW at 3.3V)
  * [Capacitive Soil Moisture Sensor v1.2](https://www.amazon.com/dp/B07H3P1NRM)
* 6x: JST-XH Connector (Header, Through-Hole, Right Angle, 3-Pin, Male)
  * [S3B-XH-A-1](https://www.digikey.com/en/products/detail/jst-sales-america-inc/S3B-XH-A-1/1556255)
* 12x: JST-XH Connector (3-Pin, Female)
  * [XHP-3](https://www.digikey.com/en/products/detail/jst-sales-america-inc/XHP-3/1651017)
  * [JST-XH 2.5mm Connector Kit](https://www.amazon.com/dp/B0DYJF6N6F)
* 36x: JST-XH Crimp Contact (22-28AWG)
  * [SXH-001T-P0.6](https://www.digikey.com/en/products/detail/jst-sales-america-inc/SXH-001T-P0-6/527370)
* 1x: USB Charging Cable
  * [USB Fast Charging Cable](https://www.amazon.com/dp/B085SBKFJR)
* 6x: 26AWG Cable (3-Pin)
  * [BNTECHGO 26 Gauge Silicone Ribbon Cable 3P](https://www.amazon.com/dp/B09X47LSMN)
* 12x: Heat Shrink Tubing (20mm Long, Optional)
* 1x: Sealant (Clear Nail Polish, Conformal Coating, or Epoxy)
* 16x: Flathead Screw M2.2x10mm
  * [Flathead Screw Set](https://www.amazon.com/dp/B0CJJLM8LX)
* 14x: 3D Printed Parts
  * [Controller_Base.3mf](./Parts/Controller_Base.3mf)
  * [Controller_Cover.3mf](./Parts/Controller_Cover.3mf) / [Controller_Cover_Handles.3mf](./Parts/Controller_Cover_Handles.3mf) (wall mount version)
  * [Sensor_Base.3mf](./Parts/Sensor_Base.3mf) (6x)
  * [Sensor_Cover.3mf](./Parts/Sensor_Cover.3mf) (6x)
* 1x: Custom PCB
  * [Soil_Moisture_Sensor_Gerbers.zip](./Gerbers/Soil_Moisture_Sensor_Gerbers.zip)
* 4x: Silicone Pads 6mm (Optional)

Before assembling the device, make sure you have all the required parts, including the 3D-printed parts and the custom PCB.

> [!NOTE]
> The 3D-printed parts do not require any special print configuration (Print Settings: 0.20mm Balanced, Infill: 15%, Nozzle: 0.4mm, Material: PLA), except that [Controller_Cover.3mf](./Parts/Controller_Cover.3mf) requires supports, since the connector slots have overhangs. For more information on ordering a custom PCB, see [Order Custom PCB](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Order%20Custom%20PCB.md).

## Assembly Instructions

Here are the assembly instructions for each device component:

* Controller: First, solder the six `Ceramic Capacitor 100nF 50V X7R (SMD, 0805)` capacitors (C1-C6) onto the bottom side of the `Custom PCB`. Next, place the `Waveshare ESP32-C6-Zero` flat on the top side of the `Custom PCB` and solder its castellated edge pads (the PCB pads extend under the module pin holes, so the joints can also be soldered through the holes from the top). Then, solder the six `JST-XH Connector (Header, Through-Hole, Right Angle, 3-Pin, Male)` connectors onto the `Custom PCB`. [Soil Moisture Sensor Assembly.pdf](./Guides/Soil%20Moisture%20Sensor%20Assembly.pdf) shows where each part sits (top side on page 1, bottom side on page 2). Insert the `Custom PCB` top side down into [Controller_Cover.3mf](./Parts/Controller_Cover.3mf), cover it with [Controller_Base.3mf](./Parts/Controller_Base.3mf), and secure both parts using four `Flathead Screw M2.2x10mm`. Attach four `Silicone Pads 6mm` to the bottom corners of the controller case.

* **Warning**: The following components require a specific orientation. Detailed instructions on how to position them on the board are provided in [Soil Moisture Sensor Board Polarity.pdf](./Guides/Soil%20Moisture%20Sensor%20Board%20Polarity.pdf).
  * Waveshare ESP32-C6-Zero (flat on the board, USB-C over the top edge, its `5V` pad at the pad marked by the silkscreen dot)
  * J1-J6 JST-XH Connectors (flat on the board, opening facing out over the nearest board edge; pin 1 at the silkscreen triangle is `GND`, the middle pin `5V`, the last pin `AOUT`)
  * Cable (straight through: `GND` to `GND`, `5V` to `VCC`, `AOUT` to `AOUT`; check each cable with a multimeter before its first use)

![Figure 1.1 (Controller)](./Images/Controller%20-%201.jpg)

![Figure 1.2 (Controller)](./Images/Controller%20-%202.jpg)

![Figure 1.3 (Controller)](./Images/Controller%20-%203.jpg)

* Soil Moisture Sensor: First, seal the `Capacitive Soil Moisture Sensor v1.2` with a thin coat of the `Sealant`: cover the cut edges of the board all the way around and the components at the connector end, keep the connector pins clean, and let the coat dry. Next, insert the sensor into [Sensor_Base.3mf](./Parts/Sensor_Base.3mf), cover it with [Sensor_Cover.3mf](./Parts/Sensor_Cover.3mf), and secure both parts using two `Flathead Screw M2.2x10mm`. Repeat for all six soil moisture sensors.

![Figure 2.1 (Soil Moisture Sensor)](./Images/Soil%20Moisture%20Sensor%20-%201.jpg)

![Figure 2.2 (Soil Moisture Sensor)](./Images/Soil%20Moisture%20Sensor%20-%202.jpg)

![Figure 2.3 (Soil Moisture Sensor)](./Images/Soil%20Moisture%20Sensor%20-%203.jpg)

![Figure 2.4 (Soil Moisture Sensor)](./Images/Soil%20Moisture%20Sensor%20-%204.jpg)

* Cable: Crimp a `JST-XH Crimp Contact (22-28AWG)` onto each wire at both ends of a `26AWG Cable (3-Pin)` and insert the contacts into a `JST-XH Connector (3-Pin, Female)` at each end. Optionally, slide two pieces of `Heat Shrink Tubing` onto the cable before attaching the second connector and shrink one behind each connector. Repeat to create six sensor cables.

![Figure 3 (Cable)](./Images/Cable.jpg)

Once the individual components are ready, follow these instructions to assemble the complete device:

* Device: Connect the `Controller` to each of the six `Soil Moisture Sensor` components using a `Cable`. Plug the `USB Charging Cable` into the USB-C port of the `Waveshare ESP32-C6-Zero` and into a 5V DC adapter (minimum 0.5A).

Make sure the following connections between the `Waveshare ESP32-C6-Zero` and each of the six `Capacitive Soil Moisture Sensor v1.2` components are correct:

| ESP32-C6-Zero | Soil Moisture Sensor |
|:-------------:|:--------------------:|
|      GND      |          GND         |
|       5V      |          VCC         |
| GPIO0...GPIO5 |         AOUT         |

![Figure 4 (Device)](./Images/Device%20-%201.jpg)

## Device Software

* Flash Device Software: Flash the prebuilt firmware in the [Binaries](./Binaries) folder to the `Waveshare ESP32-C6-Zero` with `esptool` (`pip install esptool`). Connect the module with a USB-C data cable and run the following command from inside the folder (on Windows the port is a `COM` port):

```
python -m esptool --chip esp32c6 --port /dev/ttyACM0 --baud 460800 --before default-reset --after hard-reset write-flash @flash_args
```

> [!NOTE]
> If esptool cannot connect, hold the module's `BOOT` button while plugging in the cable, then run the command again. The Waveshare ESP32-C6-Zero can be flashed before or after it is soldered to the `Custom PCB`.

* Zigbee2MQTT: Use the [Soil_Moisture_Sensor.mjs](./Integrations/Soil_Moisture_Sensor.mjs) external converter in Zigbee2MQTT. Copy the file into the `external_converters` folder next to the Zigbee2MQTT `configuration.yaml` (create the folder if it does not exist), restart Zigbee2MQTT, and then pair the device. Zigbee2MQTT 2.11.0 and later loads external converters only when `enable_external_js` is set to `true` in the `advanced` section of `configuration.yaml`; new installations have it disabled.

* Home Assistant (ZHA): Use the [Soil_Moisture_Sensor.py](./Integrations/Soil_Moisture_Sensor.py) quirk (quirks v2) in the Zigbee Home Automation integration. Copy the file into the custom quirks folder set with `custom_quirks_path` in the `zha` section of `configuration.yaml`, restart Home Assistant, and then pair the device. The quirk is not needed when the device is connected through Zigbee2MQTT.

> [!NOTE]
> The external converter is written for Zigbee2MQTT 2.2.0 or later and the quirk for Home Assistant 2026.8 or later. In ZHA the entities are named `Soil moisture 1` ... `Soil moisture 6`, `Raw value 1` ... `Raw value 6`, `Sensor voltage dry` and `Sensor voltage wet`.

> [!NOTE]
> The dry (0%) to wet (100%) range is set with the `sensor_voltage_dry` and `sensor_voltage_wet` settings in Zigbee2MQTT, or with the `Sensor voltage dry` and `Sensor voltage wet` entities in ZHA (see `Sensor Calibration`).

## Device Usage

* Connect Device to Zigbee Network: After flashing the software, power on the device to start the connection process. In Zigbee2MQTT, select `Permit Join` to allow the device to connect to the Zigbee network; in Home Assistant, add a new device in the Zigbee Home Automation integration. The built-in LED blinks until the connection completes, then turns off. If you need to reconnect the device, press and hold the `BOOT` button for more than 3 seconds: the LED lights for a second, the device forgets its network and starts searching again (the sensor calibration is kept).

* Sensor Reading: Once the device is connected to the Zigbee network, you can view the soil moisture percentage (`soil_moisture_sensor_1` ... `soil_moisture_sensor_6`) and the sensor raw value in mV (`raw_value_sensor_1` ... `raw_value_sensor_6`) for each sensor. The device reports a sensor as soon as its soil moisture percentage changes, and resends the percentage every 10 minutes. The sensor raw value is sent and updated together with a change of the soil moisture percentage only, so it does not cause any additional updates. While the percentage does not change (a sensor at 0% or 100%), the sensor raw value is also refreshed when the sensor voltage has moved by 20 mV, so that it can be used for calibration.

![Figure 5 (Home Assistant Dashboard)](./Images/Device%20-%202.jpg)

* Sensor Calibration: In Zigbee2MQTT (or ZHA), set `sensor_voltage_dry` to the sensor voltage (mV) measured in dry soil (0%) and `sensor_voltage_wet` to the sensor voltage (mV) measured in wet soil (100%). Both values must be between 0 mV and 3300 mV and differ by at least 50 mV. A value outside these limits is rejected and the previous value is restored. The values are stored on the device, so they are kept after a power cycle and after reconnecting the device. Use the sensor raw value (`raw_value_sensor_1` ... `raw_value_sensor_6`) to read the sensor voltage in dry and in wet soil.

* Identify: `Identify` from Zigbee2MQTT or Home Assistant blinks the built-in LED for the requested time.

* Waterproofing: Soil moisture sensors are usually exposed to water and require waterproofing. The sensor enclosure is not waterproof, so use nail polish, conformal coating, epoxy, or another sealant to prevent corrosion and damage to the device and sensors.

> [!NOTE]
> The device is a Zigbee router: it relays traffic for other devices and should stay plugged in.

<!--- Category: Devices, Tags: Zigbee, Soil Moisture Sensor --->