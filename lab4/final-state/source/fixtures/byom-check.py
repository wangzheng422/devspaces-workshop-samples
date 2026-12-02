import json
import os
import urllib.error
import urllib.request

endpoint = "http://workshop-model.ds331-v3-runtime.svc.example.invalid:8080/v1/chat/completions"
body = json.dumps({
    "model": "workshop-qwen",
    "messages": [{"role": "user", "content": "What is 2+2? Reply with the digit only."}],
    "temperature": 0,
    "max_tokens": 8,
}).encode()
key = os.environ["WORKSHOP_MODEL_KEY"].strip()


def call(headers):
    return urllib.request.urlopen(
        urllib.request.Request(endpoint, data=body, headers={
            "Content-Type": "application/json", **headers,
        }), timeout=60,
    )


try:
    call({})
except urllib.error.HTTPError as error:
    assert error.code == 401, error.code
    print("Without credential: HTTP", error.code)
else:
    raise SystemExit("Request without credential was accepted")

with call({"Authorization": f"Bearer {key}"}) as response:
    result = json.load(response)
    answer = result["choices"][0]["message"]["content"].strip()
    assert answer.rstrip(".") == "4", answer
    print("Workspace to ClusterIP: HTTP", response.status)
    print("Model:", result["model"])
    print("Output:", answer)
    print("Completion tokens:", result["usage"]["completion_tokens"])
