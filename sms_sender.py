import requests

def send_sms_kavenegar(api_key, receptor, message):
    url = f"https://api.kavenegar.com/v1/{api_key}/sms/send.json"
    payload = {
        "receptor": receptor,
        "message": message
    }
    try:
        resp = requests.post(url, data=payload)
        return resp.status_code == 200
    except Exception as e:
        return False