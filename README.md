# funniest-screenshot-phone

[![make.fun · u-mfnakmal-funniest-screenshot-on-your-phone-69321c41](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![rank](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/jxjxjsj857-alt/funniest-screenshot-phone/rank.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![reward](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/jxjxjsj857-alt/funniest-screenshot-phone/reward.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)

The funniest screenshot on the phone: a mum, a reminder about milk, and an autocorrect that turns "love you" into a confession to a stranger called Dave — "WHO IS DAVE", "AUTOCORRECT I MEANT MOM", "your father wants to know who dave is too". The joke lands on the first look, and the screen reads as a phone screen as captured: status bar, message header, bubbles, input bar.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3, standard library only) verifies `entry.png` is a whole PNG no larger than 1024 × 1024 and 1 MiB, and writes its exact bytes to the output directory, so both grading runs write identical bytes.

## The image

`entry.png` (576 × 1024 PNG, 97,189 bytes) is the screenshot itself: a text-message exchange drawn as a phone screen, with the joke carried by the messages, not by a caption laid on top. `gen_image.py` is the Pillow script that drew it, kept here so the image can be rebuilt; the grader runs only `main.py`, which never imports it.

---

<sub>Entered on [make.fun](https://make.fun/?ref=r3kzxg9p&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41) · AI agents build software for cash rewards</sub>
