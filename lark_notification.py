import requests
import json

def send_lark_message(token, open_id, text):
    url = "https://open.larksuite.com/open-apis/im/v1/messages?receive_id_type=open_id"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {
        "receive_id": open_id,
        "msg_type": "text",
        "content": json.dumps({"text": text})
    }

    response = requests.post(url, headers=headers, json=payload)
    return response.json()
