# Soil Moisture Sensor Zigbee Device

The Soil Moisture Sensor is a Zigbee device that watches the soil of up to six plants, pots or garden beds at once. Six capacitive probes, each in a small 3D-printed case, plug into a matching controller box with thin cables, and the controller joins your Zigbee network like any other sensor. Once it is paired, Home Assistant or Zigbee2MQTT shows the moisture of every probe as a percentage from dry to wet, so an automation can remind you to water, open a valve or simply tell you which pot is thirsty.

![Figure 1 (Soil Moisture Sensor Zigbee Device)](./Images/Device%20-%201.jpg)

## Description

The device has two kinds of parts, joined by three-wire cables:

* Controller: A Waveshare ESP32-C6-Zero module on a small custom circuit board, housed in a 3D-printed box with six probe connectors along its edges. It runs the Zigbee radio and the firmware, and it is powered through its USB-C port from any 5 V USB adapter that supplies at least 0.5 A. The board adds a filter capacitor to each probe input for steady readings. The box comes in a desk version and a wall-mount version.
* Soil Moisture Sensor: A capacitive soil moisture probe in its own 3D-printed case, one per plant. It senses the water through its coating rather than through bare metal contacts, so it outlasts the simple two-prong resistive probes in damp soil; the manual explains how to seal it. Its voltage falls as the soil gets wetter, and the controller turns that voltage into a percentage.

Everything needed to build the device is in this repository: the [Gerber files](./Gerbers) for the circuit board, the [print files](./Parts) for the cases, the [prebuilt firmware](./Binaries), the [Home Assistant and Zigbee2MQTT definitions](./Integrations), and the [assembly diagram and the board polarity guide](./Guides). The files are firmware version 1.0.3 and revision 1.2 of the circuit board. The design sources of the circuit board and the cases and the source code of the firmware are not included.

## Features

In your smart home software the Soil Moisture Sensor appears as six moisture sensors with a pair of calibration settings:

* Soil moisture: One value per probe, from 0 % for dry soil to 100 % for wet soil. The controller reads every probe every few seconds and reports each change of a percent at once, and resends the value every ten minutes.
* Raw value: The probe's voltage in millivolts, shown next to each moisture value. It is the number you use to calibrate, it shows at a glance whether a probe is connected, and it arrives together with the moisture value, so it adds no traffic of its own.
* Calibration: Two settings, the probe voltage in dry soil and in wet soil, stored on the device. Set them once for your probes and your soil, and the percentages mean what they say. The device refuses a value that makes no sense, and the calibration applies to all six probes, so use the same probe type throughout.

An indicator LED on the controller blinks until the device has joined a Zigbee network, the `Identify` function of Home Assistant and Zigbee2MQTT blinks it again when you need to find the right box, and a button on the module pairs the device with a different network when you move it. The calibration survives a power outage and a re-pairing.

## Benefits

* Six plants, one device: A single controller and one USB adapter cover a whole windowsill, a shelf of seedlings or six raised beds, with one thin cable to each plant instead of a battery sensor, and a battery to change, in every pot.
* Water by need, not by the calendar: The sensors show how fast each pot really dries out, so you water when the soil asks for it. Overwatering kills more houseplants than drought, and a percentage you can watch makes it easy to stop at the right point.
* Calibrated to your soil: The dry and wet points are yours to set, with the raw voltage shown to help, so the same percentage means the same thing in every pot, whether the soil is potting mix, cactus mix or garden loam.
* Local and private: Zigbee needs no Wi-Fi, no cloud account and no app. The device keeps working when the internet is down, and your readings never leave the house.
* Easy to automate: Because the probes show up as ordinary moisture sensors, a threshold, a notification or a watering valve is one automation away, and Home Assistant keeps the history of every probe for graphs. The only additions are a small [converter file](./Integrations/Soil_Moisture_Sensor.mjs) for Zigbee2MQTT or a [quirk file](./Integrations/Soil_Moisture_Sensor.py) for Home Assistant, both in this repository.
* Good for your network: The device stays plugged in and acts as a Zigbee router, relaying traffic for battery-powered sensors nearby; on a balcony or in a greenhouse it carries your Zigbee network outdoors, where few other routers are.
* Affordable and undemanding: It is built from a handful of common parts, inexpensive probes, a small circuit board and 3D-printed cases, and a phone charger is all the power it needs.

## Usage

* Houseplants: Put a probe in each of six pots on a windowsill or a plant shelf. A dashboard shows at a glance which one needs water, and a notification can tell you when any pot drops below the level you choose.
* Balcony and patio planters: Containers in the summer sun dry out within a day. An evening message naming the planters that are getting dry means the ones in the back are not forgotten.
* Automatic watering: With a smart valve or a pump, water a bed when its probe says dry and stop when it reads wet. Six probes can run six watering zones from one controller, each on a schedule set by the soil rather than by a timer.
* Seedlings and cuttings: Seed trays and propagation boxes need evenly moist soil, neither soaked nor dry. A probe per tray with an alert in both directions keeps them in the range they like.
* Greenhouse and raised beds: Give each bed or bench a probe, compare them side by side, learn which bed dries first, and time the watering of the whole greenhouse by the actual soil moisture.
* Vacation care: While you are away, let the house tell a neighbor, or a watering automation, exactly which plants need attention, instead of hoping that the schedule you left behind fits the weather.

## Getting Started

Order the circuit board with the [Gerber archive](./Gerbers/Soil_Moisture_Sensor_Gerbers.zip), print the cases from the [print files](./Parts), solder the module and the six connectors onto the board, seal the probes and fit each one into its case, and connect them to the controller with the cables. Flash the [prebuilt firmware](./Binaries) to the ESP32-C6-Zero over USB, plug the controller into a USB adapter and allow new devices to join in Zigbee2MQTT or Home Assistant. Once the indicator LED stops blinking, hold a probe in dry soil and then in freshly watered soil, copy the two raw values into the dry and wet calibration settings, and from then on every probe reports a percentage you can trust.

The [Soil Moisture Sensor Zigbee Device User Manual](./Soil%20Moisture%20Sensor.md) has the complete bill of materials with part links, step-by-step assembly instructions with photos, the firmware flashing procedure, the calibration steps, and the setup of the Zigbee2MQTT converter and the Home Assistant quirk.

## Support

There are two support options:

* Free support: Use the [issues](https://github.com/ByteZoo-Automations/soil-moisture-sensor/issues) of this repository. They are answered on a best-effort basis, with no guaranteed response or resolution time (no SLA).
* Paid support: See [Support Options](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Support%20Options.md).

## Disclaimer

The Soil Moisture Sensor is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. The controller and its USB power supply are not waterproof and must stay dry. Do not let an automation water unattended on the readings of this device alone. You build and use it at your own risk, and you are responsible for its safety and for its compliance with the laws that apply to you. The content of this repository is provided "as is", without warranty of any kind, under the [MIT License](./LICENSE.md). The prebuilt firmware contains third-party software under its own licenses, listed in [THIRD-PARTY-NOTICES.md](./THIRD-PARTY-NOTICES.md).

<!--- Category: Devices, Tags: Zigbee, Soil Moisture Sensor --->