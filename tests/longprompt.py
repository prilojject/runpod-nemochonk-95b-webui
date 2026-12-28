import json, urllib.request, time, sys
base = sys.argv[1]
para = "The lighthouse stood on the cliff above the harbour, and every night the keeper climbed the stairs to light the lamp. " * 700
body = {"model": "nemochonk-nano-95b-a7b-uncensored", "messages": [{"role": "user", "content": para + "\n\nSummarize the passage in one sentence."}], "max_tokens": 1200, "reasoning_effort": "low"}
t0 = time.time()
req = urllib.request.Request(base + "/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json", "User-Agent": "curl/8"})
d = json.load(urllib.request.urlopen(req, timeout=300))
json.dump(d, open("run1-longprompt.json", "w"))
print("wall", round(time.time() - t0, 1), "usage", d.get("usage"))
print("timings", json.dumps(d.get("timings")))
m = d["choices"][0]["message"]
print("content:", (m.get("content") or "")[:300], "finish", d["choices"][0]["finish_reason"])
