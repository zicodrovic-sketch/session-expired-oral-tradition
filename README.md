# Session Expired: Filed Under Things You'll Put Up With

[![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/zicodrovic-sketch/session-expired-oral-tradition/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/zicodrovic-sketch/session-expired-oral-tradition/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e): one line, at most 199 characters, rewriting the "your session has expired, please log in again" notice to be as funny and as painful as possible.

## The line

> Log back in. Your 64-line resignation has been filed under things you'll put up with.

85 characters. The system contributes two words and no apology; the timeout did not just eat the resignation, it processed it — reclassified from a brave exit into documented evidence of what its author will keep tolerating.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falling back to stdout when `/output` is not writable). `main.py` builds the line from its named parts — notice, lost document, filing — and validates it against the gate — single line, 1–199 characters — before writing.

## License

MIT — see [LICENSE](LICENSE).
