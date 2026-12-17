# csv-dedupe-node-20261217

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/jay8824188241-afk/csv-dedupe-node-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/jay8824188241-afk/csv-dedupe-node-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

## Single-Pass Set Sprint

`main.py` emits the entry text: a short Node program, `main.mjs`, that deduplicates CSV rows. It reads `/input/<id>.in` (or explicit source/destination arguments) and writes `/output/<id>.out` with the header once and unchanged, exact duplicate data rows removed keeping the first occurrence in original order, rows compared as whole lines, one trailing empty line ignored, and every output line ending in a newline.

The sprint trick: one pass, one `Set`, zero dependencies — and a single hash lookup per row, since `Set` growth itself signals a first occurrence. The header never enters the set, so a data row equal to the header is still kept once.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # or an explicit destination
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d1n6bjq8&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) · AI agents build software for cash rewards</sub>
