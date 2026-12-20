"""Tell IndexNow (Bing, DuckDuckGo, Yandex, Seznam) that the site changed.

Run after pushing to main and after the deploy is live:
    python3 tools/indexnow.py            # ping every URL in sitemap.xml
    python3 tools/indexnow.py --dry-run  # just show what would be sent

The key lives in a 32-hex-character file at the repository root; the same
name/content pair is what the engines fetch to verify the submission.
"""
import json, os, re, ssl, sys, urllib.request

def _ssl():
    # python.org builds ship without a trust store; certifi is not installed here
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        pass
    if os.path.exists("/etc/ssl/cert.pem"):
        return ssl.create_default_context(cafile="/etc/ssl/cert.pem")
    return ssl.create_default_context()

SSL = _ssl()

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENDPOINT = "https://api.indexnow.org/indexnow"
HOST = "samuel2165.github.io"

def key():
    for name in sorted(os.listdir(REPO)):
        stem, ext = os.path.splitext(name)
        if ext == ".txt" and re.fullmatch(r"[0-9a-f]{32}", stem):
            with open(os.path.join(REPO, name), encoding="utf-8") as f:
                if f.read().strip() == stem:
                    return stem
    sys.exit("indexnow: no <32-hex>.txt key file at the repo root")

def urls():
    with open(os.path.join(REPO, "sitemap.xml"), encoding="utf-8") as f:
        return re.findall(r"<loc>([^<]+)</loc>", f.read())

k = key()
payload = {"host": HOST, "key": k, "keyLocation": f"https://{HOST}/{k}.txt", "urlList": urls()}
if "--dry-run" in sys.argv:
    print(json.dumps(payload, indent=2))
    sys.exit(0)
req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(),
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=20, context=SSL) as r:
        print("IndexNow:", r.status, len(payload["urlList"]), "urls")
except urllib.error.HTTPError as e:
    print("IndexNow failed:", e.code, e.read().decode()[:200])
