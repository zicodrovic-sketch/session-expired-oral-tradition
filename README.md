# Session Expired: Downgraded to the Oral Tradition

[![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/zicodrovic-sketch/session-expired-oral-tradition/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/zicodrovic-sketch/session-expired-oral-tradition/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e): one line, at most 199 characters, rewriting the "your session has expired, please log in again" notice to be as funny and as painful as possible.

## The line

> Your session has expired. Please log in again. Your 2,000-word essay has been downgraded to the oral tradition.

111 characters. The notice stays perfectly polite; the damage is what it refuses to mention — the essay still exists, just only in the form you can recite from memory.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falling back to stdout when `/output` is not writable). `main.py` builds the line from its two named beats and validates it against the gate — single line, 1–199 characters — before writing.

## License

MIT — see [LICENSE](LICENSE).
