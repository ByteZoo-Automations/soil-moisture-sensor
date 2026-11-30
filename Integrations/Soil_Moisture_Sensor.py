"""Soil Moisture Sensor Zigbee Device (ByteZoo.com) - Home Assistant ZHA quirk (quirks v2)."""

from typing import Final

from zhaquirks.builder import (
    PERCENTAGE,
    EntityType,
    NumberDeviceClass,
    QuirkBuilder,
    ReportingConfig,
    SensorDeviceClass,
    SensorStateClass,
    UnitOfElectricPotential,
)
from zhaquirks.clusters import CustomCluster
import zigpy.types as t
from zigpy.zcl.clusters.general import AnalogInput, AnalogOutput
from zigpy.zcl.foundation import ZCLAttributeAccess, ZCLAttributeDef

# Constants (keep in sync with the firmware)
NUMBER_OF_SENSORS: Final = 6
SENSOR_ENDPOINT_BASE: Final = 1
SENSOR_REPORTING_INTERVAL_MINIMUM_SEC: Final = 1
SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC: Final = 600  # The soil moisture value is resent this often, even without a change.
SENSOR_REPORTING_THRESHOLD: Final = 0.5  # Half a percent: the device reports a change only when it is larger than this value.
SENSOR_RAW_VALUE_ATTRIBUTE_ID: Final = 0xF000  # Analog Input cluster attribute (uint32): encoded sensor raw value.
SENSOR_RAW_VALUE_MODULO: Final = 100000  # Sensor raw value (mV) = attribute value % SENSOR_RAW_VALUE_MODULO.
SENSOR_VOLTAGE_ENDPOINT_BASE: Final = SENSOR_ENDPOINT_BASE + NUMBER_OF_SENSORS
SENSOR_VOLTAGE_NAMES: Final = ("dry", "wet")
SENSOR_VOLTAGE_MINIMUM_MV: Final = 0
SENSOR_VOLTAGE_MAXIMUM_MV: Final = 3300
SENSOR_VOLTAGE_REPORTING_INTERVAL_MAXIMUM_SEC: Final = 900


class SoilMoistureAnalogInput(CustomCluster, AnalogInput):
    """Analog Input cluster (soil moisture content percentage) with the additional sensor raw value attribute."""

    class AttributeDefs(AnalogInput.AttributeDefs):
        """Attribute definitions."""

        # Encoded as soil moisture step * SENSOR_RAW_VALUE_MODULO + sensor raw value (mV). The device reports it on
        # change only, in the same message as the soil moisture change: a change of the soil moisture value exceeds the
        # reporting threshold of both attributes, a change of the sensor raw value alone never does.
        raw_value: Final = ZCLAttributeDef(
            id=SENSOR_RAW_VALUE_ATTRIBUTE_ID,
            type=t.uint32_t,
            access=ZCLAttributeAccess.Read | ZCLAttributeAccess.Report,
        )


def decode_sensor_raw_value(value: int) -> int:
    """Return the sensor raw value (mV) from the encoded attribute value."""
    return value % SENSOR_RAW_VALUE_MODULO


# Translation keys of the entities defined by this quirk
ENTITY_TRANSLATION_KEYS: Final[set[str]] = set()


def is_default_entity(entity) -> bool:
    """Return whether the entity is one of the generic ZHA entities (not defined by this quirk)."""
    return getattr(entity, "translation_key", None) not in ENTITY_TRANSLATION_KEYS


def entity_key(translation_key: str) -> str:
    """Register and return the translation key of an entity defined by this quirk."""
    ENTITY_TRANSLATION_KEYS.add(translation_key)
    return translation_key


builder = QuirkBuilder("ByteZoo.com", "SoilMoistureSensor")

# Soil moisture sensors: soil moisture content percentage and sensor raw value (read-only)
for sensor in range(1, NUMBER_OF_SENSORS + 1):
    endpoint_id = SENSOR_ENDPOINT_BASE + sensor - 1
    builder = (
        builder.replaces(SoilMoistureAnalogInput, endpoint_id=endpoint_id)
        # Replace the generic ZHA Analog Input sensor (the filter also applies to the entities defined below)
        .prevent_default_entity_creation(
            endpoint_id=endpoint_id, cluster_id=AnalogInput.cluster_id, function=is_default_entity
        )
        .sensor(
            SoilMoistureAnalogInput.AttributeDefs.present_value.name,
            AnalogInput.cluster_id,
            endpoint_id=endpoint_id,
            suggested_display_precision=0,
            device_class=SensorDeviceClass.MOISTURE,
            state_class=SensorStateClass.MEASUREMENT,
            unit=PERCENTAGE,
            reporting_config=ReportingConfig(
                min_interval=SENSOR_REPORTING_INTERVAL_MINIMUM_SEC,
                max_interval=SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC,
                reportable_change=SENSOR_REPORTING_THRESHOLD,
            ),
            translation_key=entity_key(f"soil_moisture_{sensor}"),
            fallback_name=f"Soil moisture {sensor}",
        )
        .sensor(
            SoilMoistureAnalogInput.AttributeDefs.raw_value.name,
            AnalogInput.cluster_id,
            endpoint_id=endpoint_id,
            suggested_display_precision=0,
            entity_type=EntityType.DIAGNOSTIC,
            device_class=SensorDeviceClass.VOLTAGE,
            state_class=SensorStateClass.MEASUREMENT,
            unit=UnitOfElectricPotential.MILLIVOLT,
            attribute_converter=decode_sensor_raw_value,
            # No reporting configuration: the device configures the reporting of the sensor raw value itself (on change
            # only, never on a timer), and the soil moisture sensor above binds the cluster.
            translation_key=entity_key(f"raw_value_{sensor}"),
            fallback_name=f"Raw value {sensor}",
        )
    )

# Sensor calibration: sensor voltage (mV) when dry (0%) and when wet (100%), read / write
for index, name in enumerate(SENSOR_VOLTAGE_NAMES):
    endpoint_id = SENSOR_VOLTAGE_ENDPOINT_BASE + index
    # Replace the generic ZHA Analog Output number (the filter also applies to the entity defined below)
    builder = builder.prevent_default_entity_creation(
        endpoint_id=endpoint_id, cluster_id=AnalogOutput.cluster_id, function=is_default_entity
    ).number(
        AnalogOutput.AttributeDefs.present_value.name,
        AnalogOutput.cluster_id,
        endpoint_id=endpoint_id,
        min_value=SENSOR_VOLTAGE_MINIMUM_MV,
        max_value=SENSOR_VOLTAGE_MAXIMUM_MV,
        step=1,
        unit=UnitOfElectricPotential.MILLIVOLT,
        mode="box",
        device_class=NumberDeviceClass.VOLTAGE,
        # The reporting configuration also binds the cluster, so that the device can report a value it corrected.
        reporting_config=ReportingConfig(
            min_interval=SENSOR_REPORTING_INTERVAL_MINIMUM_SEC,
            max_interval=SENSOR_VOLTAGE_REPORTING_INTERVAL_MAXIMUM_SEC,
            reportable_change=1,
        ),
        translation_key=entity_key(f"sensor_voltage_{name}"),
        fallback_name=f"Sensor voltage {name}",
    )

builder.add_to_registry()
