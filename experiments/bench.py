import json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
url, model, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
def one(i):
    body = json.dumps({"model": model, "max_tokens": 256, "temperature": 0,
        "messages": [{"role": "user", "content": f"쿠버네티스 파드와 서비스의 차이를 설명해 줘. ({i})"}]}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)["usage"]["completion_tokens"]
t = time.time()
with ThreadPoolExecutor(n) as ex:
    toks = sum(ex.map(one, range(n)))
dt = time.time() - t
print(f"{model} 동시 {n}개: {dt:.1f}초, {toks}토큰, {toks/dt:.0f} tok/s")