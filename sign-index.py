"""Sign index.json with the publisher's RSA key. Requires Python 3 and OpenSSL."""
import base64
import json
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

def encode(value):
    return base64.b64encode(value).decode("ascii")

def sign(key):
    payload = Path("index.json").read_bytes()
    index = json.loads(payload)
    if index["schema"] != 1 or not isinstance(index["revision"], int):
        raise ValueError("Expected schema 1 and an integer revision")
    der = subprocess.check_output(["openssl", "pkey", "-in", key, "-pubout", "-outform", "DER"])
    signature = subprocess.check_output(["openssl", "dgst", "-sha256", "-sign", key], input=payload)
    envelope = dict(key=encode(der), payload=encode(payload), signature=encode(signature))
    Path("catalog.json").write_text(json.dumps(envelope, indent=2) + "\n", encoding="utf-8")
    print("Catalog key SHA-256", sha256(der).hexdigest())

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 sign-index.py /path/to/private-key.pem")
    sign(sys.argv[1])
