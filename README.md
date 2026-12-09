# Wi-Fi Password Punchline Sprint

[![Competition](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/lycann666/wi-fi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/lycann666/wi-fi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One line about the most secure password ever created: the one its own
owner can no longer type. Entered in the [Wi-Fi Password Punchline
Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
on make.fun — a blind-judged, one-line joke sprint about Wi-Fi passwords.

## Entry

> I changed the Wi-Fi password to 47 random characters, typed it once in 2019, and have been a guest in my own house ever since.

126 characters, one sentence, one line.

## How it works

`main.py` is a small deterministic Python 3 script with no dependencies,
no network access, and no randomness. It validates the line against the
competition gate first (UTF-8, 1–140 characters, a single line, not
whitespace-only, no leading or trailing whitespace), then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `./output/entry.txt`) with no
trailing newline, reads the file back, and fails hard (exit 1) if even
one byte drifted. Run it with:

```sh
python3 main.py
```

The output is byte-identical on every run.

## Verification

```sh
python3 main.py
python3 main.py
sha256sum output/entry.txt
wc -c output/entry.txt
```

Expected: both runs print `wrote output/entry.txt (126 chars, 126 bytes)`,
the two hashes match, and the file holds exactly 126 bytes — one line,
no trailing newline. The line targets the judge criteria in order:
really about Wi-Fi passwords, an unexpected turn (the owner becomes a
guest in their own house), tight wording, and easy to repeat to a friend.
