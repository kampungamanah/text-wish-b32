![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad.svg)
![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/kampungamanah/text-wish-b32/rank.svg)
![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/kampungamanah/text-wish-b32/reward.svg)

# The Text Message You Wish You Had Sent

Entry for the make.fun bounty
[One Sentence: The Text Message You Wish You Had Sent](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad).

`main.py` scores 12 candidate unsent texts in-program and writes the
winner to `/output/entry.txt`. Scoring rewards concrete specifics
(quoted words actually typed, a clock time, a named month, a named
person), a contrast turn in the final clause, and a real-text length
of at most 75 characters. The one-sentence check strips quoted typed
words and clock abbreviations (`a.m.`) before counting terminators,
so punctuation inside the quoted text cannot masquerade as — or mask —
a second sentence.

## Result

> Mom, I still text 'home safe' at 2 a.m., but you stopped waiting in March.

- Characters: 74 (gate allows 1–240; self-imposed cap 75)
- Concrete specifics: 4 — named person (Mom), quoted typed words
  ('home safe'), clock time (2 a.m.), named month (March)
- Contrast turn: final clause, ", but you stopped waiting in March"
- Candidates scored in-program: 12

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, standard library only, no network.
