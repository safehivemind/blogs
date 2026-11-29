"""Does api.venice.ai forward NEAR AI E2EE v3 (reply-key bound AAD) to a NEAR-routed model?
Usage: VENICE_API_KEY=<your key> python3 v3_through_venice.py e2ee-deepseek-v4-1-flash-1017
A v3 body only decrypts upstream if v3 AAD is applied; a legacy body with a v3 header only fails if v3 is applied."""
import json, os, sys, time, urllib.request
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

BASE, KEY, MODEL = "https://api.venice.ai/api", os.environ["VENICE_API_KEY"], sys.argv[1]
CURVE = ec.SECP256K1()
OUT = {"base": BASE, "model": MODEL, "run_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cases": {}}


def http(method, path, body=None, headers=None):
    req = urllib.request.Request(BASE + path, data=body and json.dumps(body).encode(), method=method,
                                 headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json", **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, dict(r.headers), json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode()[:600]


def pub_hex(priv):
    return priv.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint).hex()


def aes_key(shared):
    return HKDF(hashes.SHA256(), 32, None, b"ecdsa_encryption").derive(shared)


def encrypt(model_hex, text, reply_pub, v3):
    recipient = ec.EllipticCurvePublicKey.from_encoded_point(CURVE, bytes.fromhex(model_hex))
    eph, nonce = ec.generate_private_key(CURVE), os.urandom(12)
    aad = b"nearai-e2ee-request-v3" + b"\x01" + bytes.fromhex(reply_pub) + b"\x00" + b"messages[].content" if v3 else None
    return pub_hex(eph) + nonce.hex() + AESGCM(aes_key(eph.exchange(ec.ECDH(), recipient))).encrypt(nonce, text.encode(), aad).hex()


def decrypt(priv, blob_hex):
    b = bytes.fromhex(blob_hex)
    eph = ec.EllipticCurvePublicKey.from_encoded_point(CURVE, b[:65])
    return AESGCM(aes_key(priv.exchange(ec.ECDH(), eph))).decrypt(b[65:77], b[77:], None).decode()


s, _, att = http("GET", f"/v1/tee/attestation?model={MODEL}&nonce={os.urandom(32).hex()}")
assert s == 200, att
MPUB = att["signing_public_key"] if att["signing_public_key"].startswith("04") else "04" + att["signing_public_key"]
OUT["attestation_meta"] = {k: att.get(k) for k in ("tee_provider", "upstream_model", "signing_address", "api_version")}
OUT["model_key"] = MPUB


def venice(c):
    return {"X-Venice-TEE-Signing-Algo": "ecdsa", "X-Venice-TEE-Client-Pub-Key": c, "X-Venice-TEE-Model-Pub-Key": MPUB}


def native(c):
    return {"X-Signing-Algo": "ecdsa", "X-Client-Pub-Key": c, "X-Model-Pub-Key": MPUB[2:]}


CASES = {
    "control_legacy": (False, lambda c: venice(c)),
    "A_venice_hdrs+X-Encryption-Version": (True, lambda c: {**venice(c), "X-Encryption-Version": "3"}),
    "B_venice_hdrs+X-Venice-TEE-Encryption-Version": (True, lambda c: {**venice(c), "X-Venice-TEE-Encryption-Version": "3"}),
    "C_native_hdrs_only": (True, lambda c: {**native(c), "X-Encryption-Version": "3"}),
    "D_both_hdr_sets": (True, lambda c: {**venice(c), **native(c), "X-Encryption-Version": "3"}),
    "E_legacy_body+X-Encryption-Version": (False, lambda c: {**venice(c), "X-Encryption-Version": "3"}),
}
for name in sys.argv[2:] or CASES:
    v3, hdrs = CASES[name]
    priv = ec.generate_private_key(CURVE)
    h = hdrs(pub_hex(priv))
    s, rh, r = http("POST", "/v1/chat/completions", {"model": MODEL, "max_tokens": 300, "stream": False,
                    "messages": [{"role": "user", "content": encrypt(MPUB, "Say hello", pub_hex(priv), v3)}]}, h)
    res = {"body_aad": "v3" if v3 else "none", "headers_sent": sorted(h), "status": s,
           "resp_headers": {k: v for k, v in rh.items() if k.lower().startswith(("x-venice", "x-encrypt", "x-signing", "x-model", "x-client"))}}
    if s == 200:
        m = r["choices"][0]["message"]
        res["raw_content_prefix"] = str(m.get("content"))[:80]
        try:
            res["decrypted"] = {k: decrypt(priv, v)[:200] for k, v in m.items() if k in ("content", "reasoning_content", "reasoning") and isinstance(v, str) and v}
        except Exception as e:  # recorded as a measurement: response not decryptable with our reply key
            res["decrypt_error"] = repr(e)
            res["raw_message"] = {k: str(v)[:300] for k, v in m.items()}
    else:
        res["error"] = r
    OUT["cases"][name] = res
    print(name, json.dumps(res)[:700], flush=True)
    time.sleep(2)
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"v3_through_venice_{MODEL}.json"), "w"), indent=1)
