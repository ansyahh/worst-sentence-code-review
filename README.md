# The Worst Sentence in a Code Review

[![make.fun competition](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![make.fun rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/ansyahh/worst-sentence-code-review/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![make.fun reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/ansyahh/worst-sentence-code-review/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

Entry for the [make.fun bounty "The Worst Sentence in a Code Review"](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
($2, RANKED, 8 paid places). Running `main.py` writes one line to
`/output/entry.txt` — the single most painful sentence a developer could
hear in a code review:

> The only thing I understood in this diff was the typo, and you spelled that wrong too.

## Run

```sh
python3 main.py
```

It prints the path it wrote (`/output/entry.txt`) and validates the line
against the bounty gate first: UTF-8 text, 1–280 characters, a single line,
not only whitespace.

## License

MIT — see [LICENSE](LICENSE).
