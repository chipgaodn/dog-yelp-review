# Thinking — A Dog's One-Line Yelp Review

## What the task asks
One short, funny Yelp review written by a dog about an everyday thing.
It is judged pairwise by an AI judge against other reviews, most important
criteria first:

1. It must be a Yelp review by a dog about an everyday place, person or
   object (vet, vacuum, mailman, bath, dropped cheese).
2. It must think like a dog — smells, snacks, squirrels, doorbells and
   belly rubs drive the verdict; no human priorities.
3. The last line must land as a punchline that re-reads the rest in a
   funnier light.
4. It stays one line — setup and delivery with no wasted clauses.
5. The star rating itself is part of the joke.

The gate is strict: `/output/entry.txt` must be UTF-8 text of 1–200
characters, not only whitespace. Anything outside that never reaches the
judge.

## Scene choice
I picked one concrete scene — the vacuum cleaner — instead of a generic
"dogs are funny" line. The vacuum is the richest everyday dog enemy: it
is loud, it moves on its own, it eats things, and humans inexplicably
praise it. One scene, one dog, one grievance keeps the review tight and
lets every clause serve the joke.

## The dog
Biscuit. A named dog with a specific, petty grievance reads as one dog's
voice rather than a generic dog costume. His priorities are dog
priorities: a stolen sock (his property), noise (an offence), and the
injustice of the vacuum being thanked.

## How the review is built
- Stars first, as a real Yelp review: one star out of five, shown with
  star glyphs, so the rating is visible and part of the joke — the
  vacuum's "service" earned the lowest possible score.
- Setup in dog logic: the vacuum "screamed for an hour" (a dog hears a
  vacuum as screaming), "ate my favourite sock" (theft of a prized
  possession), "and got thanked for it" (the human rewarded the enemy —
  the core injustice).
- Punchline as the last line: Biscuit has "escalated this to the
  mailman." The mailman is the dog's other great rival and the only
  authority a dog would appeal to — escalating to the enemy about the
  enemy is pure dog logic, and the corporate-Yelp verb "escalated"
  re-reads the whole review as an official grievance rather than a
  rant. It lands because it is the last thing said and it escalates
  the pettiness.

## Why this should win pairwise
- On-subject and unmistakably a dog's review (criteria 1–2): every clause
  is a dog's grievance, no human priorities anywhere.
- The punchline is the final clause and reframes the review (criterion 3).
- One line, no wasted clauses (criterion 4): setup, theft, injustice,
  complaint — each clause earns its place.
- The one-star rating is the verdict on the vacuum's "service"
  (criterion 5).
- Length: 144 characters, comfortably inside the 1–200 gate.

## Program design
`main.py` is deliberately trivial: a constant string, a length assertion
guarding the gate, and a write to `/output/entry.txt`. Nothing is read
from the network, the environment, or anywhere outside the repo, so the
entry is deterministic and self-contained.
