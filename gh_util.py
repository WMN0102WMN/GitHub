import os, urllib.request, json

TOKEN = os.environ["GH_TOKEN"]

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Codex",
    "Accept": "application/vnd.github.v3+json"
}
API = "https://api.github.com"

def gh(method, path, data=None):
    url = f"{API}{path}"
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body, headers=HEADERS, method=method)
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        resp = urllib.request.urlopen(req, timeout=15)
        result = resp.read()
        return json.loads(result) if result else {}
    except urllib.error.HTTPError as e:
        err = e.read().decode()
        print(f"HTTP {e.code}: {err}")
        raise

def gh_get(path):
    return gh("GET", path)

def gh_post(path, data):
    return gh("POST", path, data)

def gh_put(path, data):
    return gh("PUT", path, data)

def gh_delete(path):
    return gh("DELETE", path)
