
import json
import urllib.request
import urllib.error

from backend.config import GEMINI_API_KEY

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")

url = (
    "https://generativelanguage.googleapis.com/"
    "v1beta/models/gemini-3.1-flash-lite:generateContent"
)

payload = {
    "contents": [
        {
            "parts": [
                {"text": "Reply with OK only."}
            ]
        }
    ]
}

request = urllib.request.Request(
    url,
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY
    },
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=90) as response:
        result = json.loads(response.read().decode("utf-8"))

        print("HTTP Status:", response.status)
        print("Gemini Response:")

        print(
            result["candidates"][0]["content"]["parts"][0]["text"]
        )

except urllib.error.HTTPError as error:
    print("HTTP Error:", error.code)
    print(error.read().decode("utf-8"))

except Exception as error:
    print("Connection Error:", type(error).__name__)
    print(error)
