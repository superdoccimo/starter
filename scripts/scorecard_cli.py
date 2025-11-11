#!/usr/bin/env python3
import argparse, json, sys

WEIGHTS = {
    "has_primary_source": 3,
    "independent_corroboration": 2,
    "provenance": {"signed": 3, "known": 2, "unknown": 0},
    "media_signed": 2,
    "reply_behavior": {"engages": 2, "ignores_questions": 0, "blocks": -1},
    "source_type": {"paper": 3, "gov": 3, "news": 1, "social": 0, "other": 0}
}

def score(args):
    s = 0
    s += WEIGHTS["source_type"].get(args.source_type, 0)
    s += WEIGHTS["has_primary_source"] if args.has_primary_source else 0
    s += min(args.independent_corroboration, 3) * WEIGHTS["independent_corroboration"]
    s += WEIGHTS["provenance"].get(args.provenance, 0)
    s += WEIGHTS["media_signed"] if args.media_signed else 0
    s += WEIGHTS["reply_behavior"].get(args.reply_behavior, 0)

    verdict = "hold"
    if s >= 9:
        verdict = "credible"
    elif s <= 2:
        verdict = "do_not_amplify"

    return {"score": s, "verdict": verdict, "details": vars(args)}

def main():
    p = argparse.ArgumentParser(description="Evidence Scorecard CLI")
    p.add_argument("--title", type=str, default="")
    p.add_argument("--source-type", required=True, choices=["social","news","paper","gov","other"])
    p.add_argument("--has-primary-source", action="store_true")
    p.add_argument("--independent-corroboration", type=int, default=0)
    p.add_argument("--provenance", required=True, choices=["signed","known","unknown"])
    p.add_argument("--media-signed", action="store_true")
    p.add_argument("--reply-behavior", required=True, choices=["engages","ignores_questions","blocks"])
    args = p.parse_args()

    result = score(args)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
