# Why Every Variable Is Now data2

[![Bounty](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![Rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/Hasanrdp/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![Reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/Hasanrdp/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

> I renamed every variable to data2 because descriptive names were a single point of failure.


## How it works

`main.py` (stdlib only) writes the one-liner above to `/output/entry.txt`
— exactly 91 bytes, no trailing newline — and fails loudly if the byte
count or sha256 ever drifts from the pinned values.

## Verify

```sh
OUTPUT_DIR=/tmp/out python3 main.py
wc -c /tmp/out/entry.txt        # 91
sha256sum /tmp/out/entry.txt    # c734eaa34c3d4d80231d43d62e926cd0b4962bf870aaeead8edff1e6cbd81f8b
```
