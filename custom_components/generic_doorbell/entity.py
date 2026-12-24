import httpx

from homeassistant.const import CONF_PASSWORD, CONF_USERNAME, CONF_VERIFY_SSL
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.httpx_client import get_async_client

from .const import CONF_AUTH, DOMAIN


class DoorbellEntity(Entity):
    _attr_has_entity_name = True

    def __init__(self, entry, key):
        self.entry = entry
        self._attr_unique_id = f"{entry.entry_id}_{key}"
        self._attr_translation_key = key
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)}, name=entry.title
        )

    async def request(self, method, url):
        data = self.entry.data
        auth = None
        if user := data.get(CONF_USERNAME):
            cls = httpx.DigestAuth if data[CONF_AUTH] == "digest" else httpx.BasicAuth
            auth = cls(user, data.get(CONF_PASSWORD, ""))
        client = get_async_client(self.hass, verify_ssl=data[CONF_VERIFY_SSL])
        response = await client.request(method, url, auth=auth, timeout=10)
        response.raise_for_status()
        return response
