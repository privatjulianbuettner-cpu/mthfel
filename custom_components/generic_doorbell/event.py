from homeassistant.components.event import EventDeviceClass, EventEntity
from homeassistant.core import callback
from homeassistant.helpers.dispatcher import async_dispatcher_connect

from .const import SIGNAL_RING
from .entity import DoorbellEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([RingEvent(entry, "ring")])


class RingEvent(DoorbellEntity, EventEntity):
    _attr_device_class = EventDeviceClass.DOORBELL
    _attr_event_types = ["ring"]

    async def async_added_to_hass(self):
        await super().async_added_to_hass()
        self.async_on_remove(
            async_dispatcher_connect(
                self.hass, SIGNAL_RING.format(self.entry.entry_id), self._ring
            )
        )

    @callback
    def _ring(self):
        self._trigger_event("ring")
        self.async_write_ha_state()
