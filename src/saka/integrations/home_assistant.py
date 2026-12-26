import requests, os, json


def get_areas() -> list[str]:
    url = os.getenv("HOME_ASSISTANT_ADDRESS")
    token = os.getenv("HOME_ASSISTANT_TOKEN")
    headers = {"Authorization": f"Bearer {token}"}

    try:
        response = requests.post(
            f"{url}/api/template",
            headers=headers,
            json={"template": "{{ areas() | map('area_name') | list | tojson }}"},
            timeout=5,
        )

        areas = response.json()

        # print(f"Areas: {areas}")

        return areas
    except Exception as e:
        print(e)
        return []


def get_devices() -> list[str]:
    url = os.getenv("HOME_ASSISTANT_ADDRESS")
    token = os.getenv("HOME_ASSISTANT_TOKEN")
    headers = {"Authorization": f"Bearer {token}"}

    try:
        response = requests.get(f"{url}/api/states", headers=headers, timeout=5)

        devices = sorted(
            {
                s["attributes"]["friendly_name"]
                for s in response.json()
                if s["entity_id"].split(".")[0]
                in ("light", "fan", "switch", "media_player")
                and "friendly_name" in s["attributes"]
            }
        )

        return devices
    except Exception as e:
        print(e)
        return []


def process_ha_conversation(text: str) -> str:
    url = os.getenv("HOME_ASSISTANT_ADDRESS")
    token = os.getenv("HOME_ASSISTANT_TOKEN")
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.post(
        f"{url}/api/conversation/process",
        headers=headers,
        json={"text": text, "language": "en"},
    )

    body = response.json()
    message = body["response"]["speech"]["plain"]["speech"]

    return message
