from dotenv import load_dotenv
import os
import requests
from requests.auth import HTTPBasicAuth
import json
import logging

load_dotenv()

# Load environment variables
JIRA_DOMAIN = os.getenv("JIRA_DOMAIN")
EMAIL = os.getenv("JIRA_EMAIL")
API_TOKEN = os.getenv("JIRA_API_TOKEN")
PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY")

URL = f"{JIRA_DOMAIN}/rest/api/3/issue"

HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# Logging
logging.basicConfig(filename="monitor.log", level=logging.INFO)

def create_ticket(summary, description):
    payload = json.dumps({
        "fields": {
            "project": {"key": PROJECT_KEY},
            "summary": summary,
            "description": {
                "type": "doc",
                "version": 1,
                "content": [{
                    "type": "paragraph",
                    "content": [{"type": "text", "text": description}]
                }]
            },
            "issuetype": {"name": "Task"}
        }
    })

    try:
        response = requests.post(
            URL,
            headers=HEADERS,
            data=payload,
            auth=HTTPBasicAuth(EMAIL, API_TOKEN)
        )

        if response.status_code == 201:
            logging.info("Jira ticket created successfully")
            print("✅ Ticket created successfully")
        else:
            logging.error(f"Jira error: {response.text}")
            print("❌ Error:", response.text)

    except Exception as e:
        logging.error(f"Exception: {e}")
        print("❌ Exception:", e)
