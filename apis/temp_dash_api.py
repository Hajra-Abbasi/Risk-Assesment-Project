# Temp Dash Api.Py

'''Module description.'''

# temp_dash_api.py

import requests

def send_to_dashboard(data: dict, endpoint_url: str):
    try:
        response = requests.post(endpoint_url, json=data)
        if response.status_code == 200:
            print("✅ Dashboard updated successfully.")
        else:
            print(f"❌ Dashboard update failed. Status code: {response.status_code}")
    except Exception as e:
        print(f"❌ Error sending to dashboard: {e}")
