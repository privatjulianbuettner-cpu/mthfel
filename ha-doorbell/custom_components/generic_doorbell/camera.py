from urllib.parse import quote

import httpx
from yarl import URL

from homeassistant.components import ffmpeg
from homeassistant.components.camera import Camera, CameraEntityFeature
from homeassistant.const import CONF_PASSWORD, CONF_USERNAME

from .const import CONF_SNAPSHOT_URL, CONF_STREAM_URL
from .entity import DoorbellEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([DoorbellCamera(entry)])


class DoorbellCamera(DoorbellEntity, Camera):
    _attr_supported_features = CameraEntityFeature.STREAM

    def __init__(self, entry):
        Camera.__init__(self)
        DoorbellEntity.__init__(self, entry, "live")

    async def stream_source(self):
        url = self.entry.data[CONF_STREAM_URL]
        user = self.entry.data.get(CONF_USERNAME)
        if not user or URL(url).user:
            return url
        password = self.entry.data.get(CONF_PASSWORD, "")
        login = f"{quote(user, safe='')}:{quote(password, safe='')}@"
        return url.replace("://", "://" + login, 1)

    async def async_camera_image(self, width=None, height=None):
        if url := self.entry.data.get(CONF_SNAPSHOT_URL):
            try:
                return (await self.request("GET", url)).content
            except httpx.HTTPError:
                return None
        return await ffmpeg.async_get_image(self.hass, await self.stream_source())
