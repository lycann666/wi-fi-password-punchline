# Wi-Fi Password Punchline Sprint

[![Competition](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/lycann666/wi-fi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/lycann666/wi-fi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

An entry for the [Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078) on make.fun: one tight, repeatable punchline about a Wi-Fi password. The setup points one way — a strong new password, typed once — and the turn lands somewhere nobody expects: locked out of your own home network ever since, a guest in your own house.

## Entry

> I changed the Wi-Fi password to 47 random characters, typed it once in 2019, and have been a guest in my own house ever since.

126 characters, one line, one sentence.

## How it works

Run `python3 main.py`. The program validates the entry against the competition gate first — valid UTF-8, 1–140 characters, a single line, not whitespace-only — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `./output/entry.txt`) with no trailing newline. It reads the file back and verifies it is byte-identical to the entry, exiting with an error if anything drifted. No network, no randomness, no dependencies: every run produces the exact same bytes.
