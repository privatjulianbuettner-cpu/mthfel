# Generic Doorbell für Home Assistant (ab 2024.12)

Livebild (RTSP), Türöffner (HTTP) und Klingel-Ereignis (Webhook).

## Installation
1. Diesen Ordner als GitHub-Repository hochladen, `DEIN_GITHUB_NAME` in `manifest.json` ersetzen.
2. HACS → ⋮ → Benutzerdefinierte Repositories → URL, Typ „Integration“.
3. Herunterladen, HA neu starten.
4. Einstellungen → Geräte & Dienste → Integration hinzufügen → „Generic Doorbell“.

Ohne GitHub: `custom_components/generic_doorbell` nach `/config/custom_components/` kopieren.

Die URLs stehen in der Anleitung bzw. API-Doku deiner Klingel.

## Dashboard
Entity-IDs ggf. anpassen. Der Öffnen-Knopf fragt vorher nach.

```yaml
type: picture-glance
title: Haustür
camera_image: camera.haustur_livebild
camera_view: live
entities:
  - entity: button.haustur_tur_offnen
    tap_action:
      action: perform-action
      perform_action: button.press
      target:
        entity_id: button.haustur_tur_offnen
      confirmation:
        text: Tür wirklich öffnen?
```

## Push beim Klingeln
```yaml
alias: Es klingelt
triggers:
  - trigger: state
    entity_id: event.haustur_klingel
    not_from: unavailable
    not_to: unavailable
actions:
  - action: notify.mobile_app_DEIN_HANDY
    data:
      message: Jemand steht vor der Tür
      data:
        image: /api/camera_proxy/camera.haustur_livebild
```

## Sicherheit
- Klingel und HA nicht per Portfreigabe ins Internet stellen (Fernzugriff per VPN oder Nabu Casa).
- Der Webhook ist nur lokal erreichbar; die Webhook-ID trotzdem geheim halten.
- Zugangsdaten liegen unverschlüsselt in der HA-Konfiguration: eigenen Benutzer mit wenig Rechten anlegen.
