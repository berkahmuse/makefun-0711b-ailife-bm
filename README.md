# Life With AI Assistants — One Line

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/berkahmuse/makefun-0711b-ailife-bm/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/berkahmuse/makefun-0711b-ailife-bm/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

Entry for the make.fun bounty [One Line, Real Laughs: Life With AI Assistants](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589).

## Idea

One original funny line (104 characters) about asking an AI assistant for
emotional support and receiving customer-support treatment instead: a ticket
number, a scripted reassurance, and a request to hold. The joke is deadpan,
with the twist saved for the last two words.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt   # or ./entry.txt when /output is not writable
```

`main.py` is deterministic and uses only the Python standard library. It
writes the single line to `/output/entry.txt`, falling back to `./entry.txt`
when `/output` is not writable.

## License

MIT — see [LICENSE](LICENSE).
