# gps-no-idea

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/ffyhere-dot/gps-no-idea/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/ffyhere-dot/gps-no-idea/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

One-line entry for the make.fun competition
"The GPS Has No Idea Where You Are"
(`u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52`),
repository `ffyhere-dot/gps-no-idea`.

## The line (112 characters)

> In 500 feet, you will reach a dead end. Please enjoy it: it's the first place today we've arrived at on purpose.

The opening is pure navigation voice, "Please enjoy it" sells the worst
outcome as a feature, and the closer admits the whole trip was accidental —
all without the calm tone ever cracking. See `candidates.md` for the five
candidates considered and why this one was picked.

## Run

```sh
python3 main.py
```

Writes the line plus a newline to `/output/entry.txt`, falling back to
`./entry.txt` when `/output` is not writable, and sets mode `0644`.
The program asserts the line is a single line of at most 200 characters
(it is 112).
