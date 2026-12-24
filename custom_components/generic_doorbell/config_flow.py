import voluptuous as vol

from homeassistant import config_entries
from homeassistant.components import webhook
from homeassistant.const import CONF_NAME, CONF_PASSWORD, CONF_USERNAME, CONF_VERIFY_SSL
from homeassistant.helpers.selector import TextSelector, TextSelectorConfig, TextSelectorType

from .const import *

PASSWORD = TextSelector(TextSelectorConfig(type=TextSelectorType.PASSWORD))

SCHEMA = vol.Schema({
    vol.Required(CONF_NAME, default="Haustür"): str,
    vol.Required(CONF_STREAM_URL): str,
    vol.Optional(CONF_SNAPSHOT_URL): str,
    vol.Required(CONF_UNLOCK_URL): str,
    vol.Required(CONF_UNLOCK_METHOD, default="GET"): vol.In(["GET", "POST", "PUT"]),
    vol.Optional(CONF_USERNAME): str,
    vol.Optional(CONF_PASSWORD): PASSWORD,
    vol.Required(CONF_AUTH, default="digest"): vol.In(["digest", "basic"]),
    vol.Required(CONF_VERIFY_SSL, default=True): bool,
})


class DoorbellConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is not None:
            self._data = {**user_input, CONF_WEBHOOK_ID: webhook.async_generate_id()}
            return await self.async_step_webhook()
        return self.async_show_form(step_id="user", data_schema=SCHEMA)

    async def async_step_webhook(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title=self._data[CONF_NAME], data=self._data)
        path = webhook.async_generate_path(self._data[CONF_WEBHOOK_ID])
        return self.async_show_form(
            step_id="webhook", data_schema=vol.Schema({}),
            description_placeholders={"path": path},
        )

    async def async_step_reconfigure(self, user_input=None):
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            data = {**user_input, CONF_WEBHOOK_ID: entry.data[CONF_WEBHOOK_ID]}
            return self.async_update_reload_and_abort(
                entry, title=data[CONF_NAME], data=data
            )
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=self.add_suggested_values_to_schema(SCHEMA, entry.data),
        )
