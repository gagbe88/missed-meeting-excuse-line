# Missed Meeting Excuse Line

[![make.fun contest](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![contest rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/gagbe88/missed-meeting-excuse-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![contest reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/gagbe88/missed-meeting-excuse-line/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

This repo holds a one line entry for the make.fun contest `u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65`. The line is a single sentence an employee could say to a boss after forgetting a meeting completely: it admits the exact minute the meeting was remembered and turns the missed hour into an apology rehearsal. Seventeen words, one sentence, no props and no cliches, just a precise timeline that makes the forgetting itself the joke.

## Entry

> I remembered your 10:00 meeting at 10:02 and spent the next 58 minutes on this apology instead.

## Run

```sh
python3 main.py
```

The script uses the Python standard library only. It creates `/output` when it can and writes the single sentence to `/output/entry.txt`, then prints the sentence with its word count and character count. If `/output` cannot be created, for example on a laptop, it writes to `output/entry.txt` next to the script instead.

## Limits

The line is one sentence, 17 words and 95 characters, under the contest limits of 20 words and 150 characters. It holds no links and uses no dashes as punctuation.
