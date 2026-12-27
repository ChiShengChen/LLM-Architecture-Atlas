"""Offline application exercises. All fixtures are synthetic, never provider responses."""
import json
import math
import os
import random
import urllib.request

from . import MODELS

# Public application tasks, distinct from vendor architecture.
TASKS = {
    "dialog": ("Follow-up", "Preserve constraints", "Check required facts"),
    "vision": ("Image + question", "Read the right cell", "Verify against truth"),
    "stream": ("Timed events", "Assemble ordered chunks", "Measure first response"),
    "context": ("Evidence set", "Reserve answer space", "Count retained facts"),
    "route": ("Incoming task", "Choose effort or target", "Audit routing errors"),
    "memory": ("Checkpoint", "Restore verified facts", "Drop stale revisions"),
    "code": ("Failing case", "Propose a change", "Check held-out inputs"),
    "extract": ("Source record", "Return typed fields", "Validate schema"),
    "tools": ("Requested calculation", "Validate tool arguments", "Recheck result"),
    "ui": ("Viewport", "Map target coordinates", "Check hit region"),
    "reason": ("Test problem", "Bound search effort", "Verify answer"),
    "preference": ("Human rankings", "Fit a reward margin", "Check preference loss"),
}


def scenario(m, seed=7, length=12):
    """Produce a small, verifiable task, including correct and counterexample outputs."""
    rng = random.Random(m["id"] + str(seed))
    a, b = rng.sample(range(4, 24), 2)
    task = m["kind"]
    if task == "preference":
        # Pairwise logistic preference model over a single reward difference.
        gap = 0.
        losses = []
        for _ in range(length):
            losses.append(math.log1p(math.exp(-gap)))
            gap += .4 / (1+math.exp(gap))
        return {"prompt": "Prefer A over B. Which gets the higher learned score?",
                "expected": "A", "fixture": "A" if gap > 0 else "B", "negative": "B",
                "observed": [round(losses[0], 4), round(losses[-1], 4)]}
    if task == "dialog":
        prompt = f"Draft mentions {a} birds. Correction: only {b} birds. Output the updated count only."
        truth, bad = b, a
        answer = int(prompt.split("only ")[1].split()[0])
    elif task == "vision":
        # Text counterpart of a tiny chart. We do not claim to run vision inference.
        prompt = f"Chart transcription: North={a}, South={b}. Return South minus North."
        truth, bad = b-a, a-b
        answer = dict(North=a, South=b)["South"] - a
    elif task == "stream":
        chunks = [(2, b, 480), (1, a, 150)]
        prompt = f"Events (seq,value,time ms) {chunks}. Return the first arrival's value."
        truth, bad = a, b
        answer = min(chunks, key=lambda c: c[2])[1]
    elif task == "context":
        records = list(range(length))
        records[length//2] = a*100
        budget = max(2, length-2)
        prompt = f"Data {records}. With a prefix budget of {budget} entries, give the largest retained value."
        truth, bad = max(records[:budget]), min(records)
        answer = sorted(records[:budget])[-1]
    elif task == "route":
        effort = (a+b) % 8
        prompt = f"Policy: route difficulty >= 4 to deep, else fast. Difficulty {effort}. Give one word."
        truth, bad = ("deep","fast") if effort >= 4 else ("fast","deep")
        answer = ["fast","deep"][effort//4]
    elif task == "memory":
        log = [(3, a, True), (4, b, False), (1, b, True)]
        prompt = f"Entries (revision,value,verified) {log}. Return the latest verified value."
        truth, bad = a, b
        answer = max(t for t in log if t[-1])[1]
    elif task == "code":
        prompt = f"median([0,{a},{b},50]) with the usual even-length rule. Return only the number."
        truth, bad = (a+b)/2, max(a,b)
        ordered = sorted([0, a, b, 50])
        answer = sum(ordered[1:3])/2
    elif task == "extract":
        prompt = f"Record {a}: quantity {b}, unit kg. Return JSON with integer qty and string unit only."
        truth, bad = {"qty": b, "unit": "kg"}, {"qty": str(b), "unit": "kg"}
        answer = json.loads(json.dumps({"qty": b, "unit": "kg"}))
    elif task == "tools":
        prompt = f"A rectangle is {a} by {b}. Use multiplication and return the area only."
        call = {"op":"multiply","args":[a,b]}
        if call["op"] != "multiply" or not all(type(x) is int for x in call["args"]):
            raise ValueError("Unapproved tool arguments")
        answer = math.prod(call["args"])
        truth, bad = a*b, 2*(a+b)
    elif task == "ui":
        prompt = f"Button: x={a}, width={2*b}, device scale=2. Return center x in device pixels."
        truth, bad = (a+b)*2, a+b
        left, right = 2*a, 2*(a+2*b)
        answer = (left+right)//2
    elif task == "reason":
        prompt = f"Smallest positive n with n*n >= {a*b}? Return the integer only."
        truth, bad = 1+math.isqrt(a*b-1), math.isqrt(a*b-1)
        answer = next(i for i in range(1, a*b+1) if i*i >= a*b)
    else:
        raise ValueError(task)
    return {"prompt": prompt, "expected": truth, "fixture": answer, "negative": bad}


def check(expected, answer):
    if isinstance(expected, dict):
        return (isinstance(answer, dict) and answer.keys() == expected.keys() and
                all(type(answer[k]) is type(v) and answer[k] == v for k,v in expected.items()))
    return not isinstance(answer, bool) and answer == expected


PROVIDERS = {
    "OpenAI": ("https://api.openai.com/v1/responses", "OPENAI_API_KEY"),
    "xAI": ("https://api.grok.com/v1/responses", "XAI_API_KEY"),
    "Anthropic": ("https://api.anthropic.com/v1/messages", "ANTHROPIC_API_KEY"),
    "Google": ("https://generativelanguage.googleapis.com/v1beta/interactions", "GEMINI_API_KEY"),
}


def prepare(m, prompt):
    if not m.get("api"):
        raise ValueError("Historical or unverified endpoint. Use the offline exercise.")
    provider = m["org"]
    payload = dict(model=m["api"], input=prompt)
    headers = {"Content-Type":"application/json"}
    if provider == "Anthropic":
        headers["anthropic-version"] = "2026-10-21"
        payload = dict(model=m["api"], max_tokens=1024, messages=[dict(role="user", content=prompt)])
    elif provider == "Google":
        headers["Api-Revision"] = "2026-05-20"
    else:
        payload["max_output_tokens"] = 1024
    return PROVIDERS[provider][0], headers, payload


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def live(m, prompt):
    """Opt-in, single paid request. No credentials in offline examples or logs."""
    url, headers, payload = prepare(m, prompt)
    key_name = PROVIDERS[m["org"]][1]
    key = os.environ.get(key_name)
    if not key:
        raise ValueError(f"Set {key_name} locally. Never commit API keys.")
    header = {"Anthropic":"x-api-key", "Google":"x-goog-api-key"}.get(m["org"],"Authorization")
    headers[header] = ("Bearer " if header == "Authorization" else "") + key
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers=headers)
    with urllib.request.build_opener(NoRedirect).open(req, timeout=120) as resp:
        response = json.load(resp)
    return {"kind":"live API response", "response":response}


def exercise(m, seed=7, length=12):
    case = scenario(m, seed, length)
    result = dict(kind="synthetic contract test", task=m["kind"], **case)
    result["positive_pass"] = check(case["expected"], case["fixture"])
    result["negative_rejected"] = not check(case["expected"], case["negative"])
    if m.get("api"):
        result["dry_run_payload"] = prepare(m, case["prompt"])[-1]
    if not result["positive_pass"] or not result["negative_rejected"]:
        raise AssertionError(m["id"])
    return result
