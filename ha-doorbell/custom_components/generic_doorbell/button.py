import httpx

from homeassistant.components.button import ButtonEntity
from homeassistant.exceptions import HomeAssistantError

from .const import CONF_UNLOCK_METHOD, CONF_UNLOCK_URL
from .entity import DoorbellEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([UnlockButton(entry, "unlock")])


class UnlockButton(DoorbellEntity, ButtonEntity):
    _attr_icon = "mdi:door-open"

    async def async_press(self):
        try:
            await self.request(
                self.entry.data[CONF_UNLOCK_METHOD], self.entry.data[CONF_UNLOCK_URL]
            )
        except httpx.HTTPError as err:
            # URL nicht ausgeben, sie kann Zugangsdaten enthalten
            raise HomeAssistantError(
                f"Türöffner fehlgeschlagen ({type(err).__name__})"
            ) from None
