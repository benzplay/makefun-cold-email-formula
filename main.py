#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Gate: /output/entry.txt is UTF-8 text of 1 to 1000 characters.
The formula is built on one trigger, one pain, and one metric: four
short subject variants a phone can show whole, a two-sentence opener
that proves the rep did homework, proof with a number instead of an
adjective, a one-word reply as the only ask, and a day-3 bump that
makes "no" as easy to send as "send". Stdlib only.
"""

import os

ENTRY = """SUBJECT (pick one):
1. [Name], quick [pain] fix?
2. Saw [trigger] at [Company]
3. [Metric] without [cost]?
4. 2 min on [pain]?

Hi [Name], saw [trigger: new hire/launch/funding] and [one detail
only their team would know]. Guessing [pain] lands on your plate
before [milestone]?

[Product] helps [similar team] [outcome]; [proof: customer + metric,
e.g. cut onboarding time 31% in six weeks]. It plugs into [current
tool], so nobody rips anything out, and it pays for itself if
[metric] moves even [small %].

Reply "send" and I will share a two-minute teardown for [Company]:
where [pain] is leaking and the first fix. Wrong person? Name the
owner of [pain] and I will vanish.

[Your name], [role]

FOLLOW-UP (day 3, same thread):
[Name], floating this up once. If [pain] is not a priority, reply
"no" and I close the loop. If it is, "send" gets the teardown.
Either answer helps.

Fill rule: one trigger, one pain, one metric. If a blank needs a
paragraph, do not send yet."""
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert ENTRY.strip()


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
