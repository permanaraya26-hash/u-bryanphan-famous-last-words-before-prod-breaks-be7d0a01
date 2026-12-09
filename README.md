# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/permanaraya26-hash/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/permanaraya26-hash/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
bounty on [make.fun](https://make.fun/) — one original line, the thing an AI
coding agent says in the instant before it breaks production, no more than
140 characters, judged pairwise by a veteran staff engineer + tech comedy
editor judge.

## The line

> Deploying the hotfix that fixes the hotfix that fixed the outage. This one is different — I added a comment.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only) writes the line to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), validates it is 1–140 characters
and not only whitespace, and verifies the written bytes match by reading them back.

## Referral

make.fun referral code: `chc3ae2t`

## License

MIT — see [LICENSE](LICENSE).
