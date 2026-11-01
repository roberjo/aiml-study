# W1 study guide

Everything for the Learn half of W1. There are deliberately no answers here: prompts work only if
you try them first. Put your answers in [README.md](README.md).

The order matters. You built the raw pass before watching the videos, so the videos are now a
second look at code you've already written. Use that: predict, watch, then fix what you got wrong.

| Session | Time | Work |
|---|---|---|
| Weeknight 1 | 90 min | Closed-book retest, then chapters 1–4 |
| Weeknight 2 | 90 min | Chapters 5–7, then Crash Course intro and prerequisites |
| Saturday | 4 h | `raw_part2.py`, the two code fixes, the benchmark rerun, the landscape note |
| Sunday | 15 min | Capture headings, `LOG.md`, tick the [W1 issue](https://github.com/roberjo/aiml-study/issues/2) |

## 1 · Closed-book retest (15 minutes, before any video)

Paper only, no notebook, no README. Mark anything you hesitate on, and watch that chapter hardest.

1. Without using a formula, write the matrix for a 90° counterclockwise rotation.
2. Draw where the unit square goes under `[[2, 1], [0, 1]]`. What's its area?
3. Compute `[[1, 2], [3, 4]] · (5, 6)` by columns, then again by rows.
4. For `A @ B` with shapes (2, 3) and (3, 4): what's the output shape, and why must the middle
   numbers match? Say it in terms of transformations.
5. Why does the rightmost matrix in `A @ B` act first?
6. What does a negative determinant look like?
7. In your own words, why is a matrix with det = 0 impossible to undo?

## 2 · Essence of Linear Algebra, chapters 1–7

Links: [YouTube playlist](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab).
Each chapter also has a written version on the 3Blue1Brown site, linked below. Pause at each
"pause and ponder" and actually do it: that's where the learning is.

| Ch. | Lesson | Before you watch, predict | Exercised in |
|---|---|---|---|
| 1 | [Vectors](https://www.3blue1brown.com/lessons/vectors) | A physicist, a programmer, and a mathematician each define "vector". How do they differ? | `dot`, `matvec` |
| 2 | [Span and basis](https://www.3blue1brown.com/lessons/span) | When do two 2D vectors fail to reach the whole plane? What about three 3D vectors? | `raw_part2.py`: span play |
| 3 | [Linear transformations](https://www.3blue1brown.com/lessons/linear-transformations) | What two things must stay true of grid lines for a map to be linear? | `rotation`, `shear`, `matvec` |
| 4 | [Multiplication as composition](https://www.3blue1brown.com/lessons/matrix-multiplication) | Is matrix multiplication associative? Argue it without any algebra. | `matmul` |
| 5 | [3D transformations](https://www.3blue1brown.com/lessons/3d-transformations) | How big is the matrix for a map from 3D to 3D, and what does each column mean? | `raw_part2.py`: `rotation_x`, `rotation_z` |
| 6 | [The determinant](https://www.3blue1brown.com/lessons/determinant) | Why should det(AB) = det(A)·det(B)? Picture areas, not formulas. | `det2`, `raw_part2.py`: `det3` |
| 7 | [Inverse, column space, null space](https://www.3blue1brown.com/lessons/inverse-matrices) | If a 3D map flattens space onto a plane, which inputs land on zero? | `inverse2`, `raw_part2.py`: `rank`, `null_space` |

Afterward, for each chapter, write one sentence in your own words with the video closed. If you
can't, that's the chapter to rewatch. Then go back to the retest and fix your answers in a
different color: those corrections are your best material for **Mistakes**.

## 3 · Google ML Crash Course intro (about 40 minutes)

1. [Intro to Machine Learning](https://developers.google.com/machine-learning/intro-to-ml), about
   20 minutes. Do its [Test Your Understanding](https://developers.google.com/machine-learning/intro-to-ml/understanding) page.
2. [Prerequisites and prework](https://developers.google.com/machine-learning/crash-course/prereqs-and-prework).
   Use it as an audit: mark each listed topic **solid**, **rusty**, or **new**.

Write the rusty and new list into the README. Three of the items are worth a hard look now,
because the program leans on them soon and W1 doesn't teach them:

- **Statistics** (mean, median, outliers, standard deviation, histograms): W2 uses all of these.
- **Logarithms and the sigmoid:** log scales are already in your benchmark, and sigmoid arrives
  with classification in W5.
- **Derivatives and the chain rule:** the Crash Course calls these optional, but your W4 gradient
  descent and W7 micrograd depend on them. If this is rusty, plan the time before W4, not during.

## 4 · The AI landscape

The week's title promises this, and neither the videos nor the notebooks cover it. The goal is a
map you can place every later week on. This part is the stable structure; the current state of
the field is your job below, because it changes monthly and anything written here would go stale.

### The nesting

```
AI            software doing things that seem to need intelligence (includes hand-written rules)
└─ ML         software that learns behavior from data rather than being told the rules
   └─ DL      ML using many-layered neural networks
      └─ GenAI  models that create new content, such as text, images, and code
```

The layers are loose in practice. People say "AI" for all of it, and a gradient-boosted tree
(no neural network in sight) is ML but not DL. Fraud systems at many companies still mix rules
with models, so the top layer hasn't gone away.

### The four kinds of ML

Google's [What is ML?](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml)
page names these four:

| Type | Learns from | Program example |
|---|---|---|
| Supervised | Examples with the right answers | W4 premium prediction, W9 fraud |
| Unsupervised | Data with no answers, looking for structure | W6 K-Means |
| Reinforcement | Rewards and penalties for actions | Not covered in this program |
| Generative | Large bodies of content, to produce more like it | W10 onward |

### The stack this program climbs

| Layer | Question it answers | Weeks |
|---|---|---|
| Data | What do we have, and can we trust it? | W2–3 |
| Classic ML | Can we predict this from a table? | W4–6, W9 |
| Neural networks | What if the model learns its own features? | W7 |
| LLMs | How do these work, and how do we talk to them? | W10 |
| Evals and guardrails | How would we know it's right, and safe? | W11, W13 |
| Retrieval | How do we ground answers in our own documents? | W12, W15 |
| Agents | What if the model takes actions, not just gives answers? | W16–19 |
| Deployment and monitoring | How does it survive contact with real use? | W20–23 |

### Where this week's math shows up

| You wrote | It comes back as | Week |
|---|---|---|
| `matvec` | Linear regression's predictions: a data matrix times a weight vector | W4 |
| `inverse2`, `rank` | Solving regression with the normal equations, and why that can fail | W4 |
| `matmul` | One layer of a neural network, and why GPUs matter | W7 |
| `dot` | Comparing embeddings to find similar text | W12 |

### Your landscape note (Saturday, 45 minutes)

Write about a page in the README's **AI landscape** section.

1. **Draw the map from memory,** then compare it with the tables above.
2. **Classify these** by type, and say whether ML is even the right tool. Write down your reasoning
   before those weeks arrive, and check yourself when you reach them:
   - Flag fraudulent card transactions.
   - Group machines by failure pattern when nobody has labeled the failures.
   - Sort support tickets into categories.
   - Check whether a receipt follows a written expense policy.
   - Answer questions about a regulation, with citations.
   - Calculate the interest owed on a loan.
3. **Take a current snapshot.** Skim the [Stanford AI Index](https://hai.stanford.edu/ai-index) and
   the [State of AI Report](https://www.stateof.ai/). Record three things that surprised you, each
   with its source and date. Treat both as a starting point: note who published each claim and how
   they measured it. That habit is W11 arriving early.
4. **Check your own stack.** Look at [src/aiml/llm.py](../../src/aiml/llm.py). Which providers and
   models does it use, and are those defaults still available on the free tiers?

## 5 · Back into your own code

Three small experiments on `raw.py` and `build.py`. Each one is a prediction first.

**A shape bug that doesn't raise an error.** Predict what this should do, then run it:

```python
matmul(np.eye(2), np.arange(6.0).reshape(3, 2))
```

Why did your checks pass with this behavior in place? `matvec` and `dot` have a related problem.
Fix all three, and explain in the README why a loud failure is better than a quiet answer here.

**Singular on paper, not in floats.** Question 4 in `raw_part2.py` walks through this one. Once
you've done it, decide what `inverse2` should do instead of testing `det == 0`.

**Test your own claim.** Your README says that at large enough n "the slope should rise toward
3". That's a hypothesis, and you haven't tested it yet. You also missed writing down a guess last
time, so do this one properly. **Write these down first:**

- Your slope from n = 800 to n = 1600.
- The speedup at n = 1600, compared with 500× at n = 400: bigger, smaller, or the same?

Then add 800 and 1600 to `sizes` in `build.py`. Expect a minute or two, because each size runs
seven times, and don't add 3200 without lowering `repeats`. Record your guess, the result, and why
you think any gap exists. Compare your line with NumPy's too.

## Done when

- [ ] Retest taken, then corrected after the videos
- [ ] Chapters 1–7 watched, each with its one sentence
- [ ] Crash Course intro done and prerequisites audited
- [ ] `raw_part2.py` working, with **your own** checks passing and the questions answered
- [ ] The three experiments in section 5 done
- [ ] Landscape note written
