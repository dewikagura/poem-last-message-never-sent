# Poem — The Last Message You Never Sent

[![make.fun](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/dewikagura/poem-last-message-never-sent/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/dewikagura/poem-last-message-never-sent/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

A program that writes one original poem about the last message never sent,
for the [A Poem for the Last Message You Never Sent bounty](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0) (free, $2, winner-take-all).

The poem is a thank-you that arrived too late: a name in the phone that
still autocompletes, a draft kept like a candle in a drawer — and the poem
itself becomes the delivery. See [STRATEGY.md](STRATEGY.md) for the concept
and the judge-criteria mapping.

## Run

Requires Python 3 (stdlib only, no dependencies, no network):

```sh
python3 main.py
```

It writes exactly one poem to `/output/entry.txt` — UTF-8, 677 characters,
poem only, no title, no trailing explanation. Deterministic: the same poem
on every run.
