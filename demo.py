"""CLI for offline demos and opt-in calls to selected current provider endpoints."""
import argparse
import json
from atlas import MODELS, structural
from atlas import interfaces


def run(name, seed=7, length=12, live=False):
    model = MODELS[name]
    if live:
        if "api" not in model:
            raise ValueError("No verified live example for this model.")
        return interfaces.live(model, interfaces.scenario(model, seed, length)["prompt"])
    if structural(model):
        import torch
        from atlas.network import exercise
        torch.set_num_threads(1)
        return exercise(model, seed, length)
    return interfaces.exercise(model, seed, length)


def main(default=None):
    p = argparse.ArgumentParser(description=__doc__)
    if default is None:
        p.add_argument("name", nargs="?", help="model ID or all")
        p.add_argument("--list", action="store_true")
    p.add_argument("--live", action="store_true", help="one network request, may incur charges")
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--length", type=int, default=12)
    args = p.parse_args()
    if getattr(args,"list",False):
        for i, m in MODELS.items():
            print(f"{i:24} {m['year']}  {m['name']}" + ("  [live]" if m.get("api") else ""))
        return
    name = default or args.name or "nanbeige-42"
    if not 8 <= args.length <= 96:
        p.error("Choose --length 8 through 96 for these CPU examples")
    if name != "all" and name not in MODELS:
        p.error("Unknown ID. See python demo.py --list")
    if args.live and (name == "all" or not MODELS[name].get("api")):
        p.error("Use --live with a single model marked [live]")
    for i in (MODELS if name == "all" else [name]):
        try:
            result = run(i, args.seed, args.length, args.live)
        except ValueError as exc:
            p.error(str(exc))
        print(json.dumps({"id":i, **result}, ensure_ascii=False, indent=None if name=="all" else 2))


if __name__ == "__main__":
    main()
