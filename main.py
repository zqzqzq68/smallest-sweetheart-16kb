import json, os, re
W = re.compile(r"[^\W_]+")
M = {"happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe", "angry": "vent", "excited": "woohoo", "lonely": "beside", "bored": "game"}
def ws(s):
    return W.findall(s)
def ns(s):
    return [w for w in ws(s) if w[0].isupper() and w != "I"]
f = [x for x in os.listdir("/input") if x.endswith(".in")][0]
c = json.load(open("/input/" + f, encoding="utf-8"))
m = c["message"]
mw = {w.lower() for w in ws(m) if len(w) > 2}
r = []
for h in c["history"]:
    if h.startswith("user: ") and mw & {w.lower() for w in ws(h[6:]) if len(w) > 2}:
        r += [n for n in ns(h[6:]) if n not in r]
b = []
for n in ns(m):
    if n not in b:
        b.append(n)
s = c["name"] + ", " + M[c["mood"]] + ", " + ("i remember " + " ".join(r) + ", " if r else "") + "i am here for you"
p = []
for h in reversed(c["history"]):
    if h.startswith("companion: "):
        p = [w.lower() for w in ws(h[11:])]
        break
if [w.lower() for w in ws(s)] == p:
    s += " again"
open("/output/" + f[:-3] + ".out", "w", encoding="utf-8").write(json.dumps({"reply": s, "remember": b[:10]}, ensure_ascii=False) + "\n")
