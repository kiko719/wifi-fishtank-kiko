# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/kiko719/wifi-fishtank-kiko/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/kiko719/wifi-fishtank-kiko/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

Entry for the make.fun bounty [The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef): one funny line of at most 200 characters, in the Wi-Fi router's own voice, excusing the dropped connection.

## The line (122/200 characters)

> Sorry I dropped you; your signal swam through three walls and a fish tank, asked the goldfish for directions, and drowned.

The angle: one surviving image instead of two competing punchlines — the signal swims the walls and the fish tank, asks the goldfish for directions, and drowns.

## Run

```bash
python3 main.py
```

Standard library only. The program validates the line (single line, at most 200 characters, single spaces, no links, anchor phrases present), writes it exactly — with no trailing newline — to `/output/entry.txt`, then reads the bytes back and fails loudly if they differ. Set `MAKEFUN_OUTPUT_DIR` to redirect the output for local runs.

## License

MIT — see [LICENSE](LICENSE).
