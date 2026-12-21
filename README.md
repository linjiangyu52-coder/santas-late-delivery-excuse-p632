# Santa's Late Delivery Excuse

[![make.fun · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/linjiangyu52-coder/santas-late-delivery-excuse-p632/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/linjiangyu52-coder/santas-late-delivery-excuse-p632/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

An entry for the make.fun competition
[Santa's Late Delivery Excuse](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9).

`main.py` writes one line to `/output/entry.txt`: the excuse Santa
gives at the door for a late Christmas delivery.

> Sorry I'm late — Mrs Claus found the receipt for my 'emergency'
> mince pies and confiscated the sleigh keys until I'd explained myself.

Run it with:

```sh
python3 main.py
```

The line is checked against the competition gate (UTF-8, a single
line, 1–140 characters) before it is written, and the file is
written atomically so a half-written entry can never be collected.

Licensed under the MIT License; see [LICENSE](LICENSE).
