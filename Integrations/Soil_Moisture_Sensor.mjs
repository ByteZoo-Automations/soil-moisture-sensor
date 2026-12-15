import * as exposes from 'zigbee-herdsman-converters/lib/exposes';
import { deviceEndpoints, identify, numeric, setupConfigureForBinding } from 'zigbee-herdsman-converters/lib/modernExtend';

// Constants
const NUMBER_OF_SENSORS = 6;
const SENSOR_ENDPOINT_BASE = 1;
const SENSOR_REPORTING_INTERVAL_MINIMUM_SEC = 1;
const SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC = 600; // The soil moisture value is resent this often, even without a change.
const SENSOR_REPORTING_THRESHOLD = 0.5; // Half a percent: the device reports a change only when it is larger than this value.
const SENSOR_VALUE_PRECISION = 0;
const SENSOR_RAW_VALUE_ATTRIBUTE_ID = 0xf000; // Analog Input cluster attribute (uint32): encoded sensor raw value.
const SENSOR_RAW_VALUE_MODULO = 100000; // Sensor raw value (mV) = attribute value % SENSOR_RAW_VALUE_MODULO.
const SENSOR_VOLTAGE_ENDPOINT_BASE = SENSOR_ENDPOINT_BASE + NUMBER_OF_SENSORS;
const SENSOR_VOLTAGE_NAMES = ['dry', 'wet'];
const SENSOR_VOLTAGE_MINIMUM_MV = 0;
const SENSOR_VOLTAGE_MAXIMUM_MV = 3300;

// Generate endpoints dictionary
const endpointMapping = {};
for (let i = 0; i < NUMBER_OF_SENSORS; i++) {
  const endpointId = SENSOR_ENDPOINT_BASE + i;
  endpointMapping[`sensor_${endpointId}`] = endpointId;
}

// Generate sensor voltage endpoints dictionary (sensor calibration)
const sensorVoltageEndpointMapping = {};
for (let i = 0; i < SENSOR_VOLTAGE_NAMES.length; i++) {
  sensorVoltageEndpointMapping[SENSOR_VOLTAGE_NAMES[i]] = SENSOR_VOLTAGE_ENDPOINT_BASE + i;
}

// Sensor raw value (sensor voltage in mV, read-only) of each sensor.
// The device sends it in the same report as a soil moisture change, never on a timer. It is published together with the soil
// moisture value only, so it never triggers an update on its own (a raw value received alone, as the device sends it after a
// join and during calibration, is kept until the soil moisture value that follows it arrives).
const sensorRawValues = new Map();
const sensorRawValue = {
  exposes: Object.keys(endpointMapping).map((endpointName) =>
    exposes.presets
      .numeric('raw_value', exposes.access.STATE)
      .withUnit('mV')
      .withDescription('Sensor raw value (sensor voltage)')
      .withEndpoint(endpointName)
      .withCategory('diagnostic'),
  ),
  fromZigbee: [
    {
      cluster: 'genAnalogInput',
      type: ['attributeReport', 'readResponse'],
      convert: (model, msg, publish, options, meta) => {
        const endpointName = Object.keys(endpointMapping).find((name) => endpointMapping[name] === msg.endpoint.ID);
        if (endpointName === undefined) return;
        const key = `${msg.device.ieeeAddr}/${msg.endpoint.ID}`;
        if (SENSOR_RAW_VALUE_ATTRIBUTE_ID in msg.data) {
          sensorRawValues.set(key, msg.data[SENSOR_RAW_VALUE_ATTRIBUTE_ID] % SENSOR_RAW_VALUE_MODULO);
        }
        if (!('presentValue' in msg.data) || !sensorRawValues.has(key)) return;
        return { [`raw_value_${endpointName}`]: sensorRawValues.get(key) };
      },
    },
  ],
  isModernExtend: true,
};

// Default Export
export default {
  zigbeeModel: ['SoilMoistureSensor'],
  model: 'SoilMoistureSensor',
  vendor: 'ByteZoo.com',
  description: 'Soil Moisture Sensor Zigbee Device',
  extend: [
    deviceEndpoints({ endpoints: { ...endpointMapping, ...sensorVoltageEndpointMapping } }),
    numeric({
      name: 'soil_moisture',
      cluster: 'genAnalogInput',
      attribute: 'presentValue',
      description: 'Soil moisture content percentage',
      endpointNames: Object.keys(endpointMapping),
      valueMin: 0.0,
      valueMax: 100.0,
      unit: '%',
      precision: SENSOR_VALUE_PRECISION,
      access: 'STATE_GET',
      reporting: {
        min: SENSOR_REPORTING_INTERVAL_MINIMUM_SEC,
        max: SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC,
        change: SENSOR_REPORTING_THRESHOLD,
      },
    }),
    sensorRawValue,
    numeric({
      name: 'sensor_voltage',
      cluster: 'genAnalogOutput',
      attribute: 'presentValue',
      description: 'Sensor voltage used for calibration (dry = 0%, wet = 100%)',
      endpointNames: Object.keys(sensorVoltageEndpointMapping),
      valueMin: SENSOR_VOLTAGE_MINIMUM_MV,
      valueMax: SENSOR_VOLTAGE_MAXIMUM_MV,
      valueStep: 1,
      unit: 'mV',
      precision: 0,
      access: 'ALL',
      entityCategory: 'config',
    }),
    identify(), // Identify button with the option identify_timeout: the built-in LED blinks
    {
      // Bind the sensor voltage endpoints, so that the device can report a value it corrected (e.g. rejected write).
      configure: [setupConfigureForBinding('genAnalogOutput', 'input', Object.keys(sensorVoltageEndpointMapping))],
      isModernExtend: true,
    },
  ],
};
