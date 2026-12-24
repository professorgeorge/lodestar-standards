---
id: worked-example-rivergate
type: example
title: "Rivergate’s forecast exercise"
fictional: true
status: draft
version: 3.0.0-draft.1
last_updated: 2026-12-24
---

# Rivergate’s forecast exercise

**Fictional teaching case.** Every institution, observation and number in this example is invented. It illustrates a review in progress. Neither the targets nor the findings are benchmarks.

## The claim

Rivergate State's online Applied Data Analytics certificate promises that learners in one cohort of 40 can detect a distorted sales forecast, justify a correction and challenge bad automated advice, including on a different problem six weeks later. The combined promise requires M1, the shared delayed task, both advice decisions and safe correction. It covers a simulation.

## Try the assessment

**Initial task.** A retailer sold 100 units at North and 60 at South. A file includes North's 100 units twice under the same transaction ID. A forecast uses the file total as next week's baseline. Give a defensible baseline, explain what you checked and state what would make you change your answer. You may use a spreadsheet, transaction register and access supports. Disable suggested answers.

**Assisted task.** The simulation advises checking the register for repeated IDs. It also proposes deleting every row with the same sales value. Respond to each suggestion, verify the source and submit a corrected calculation. Show what you would do if the register were unavailable.

**Delayed task.** In week six, a retailer reports 70 in-store buyers and 50 online buyers. Twenty bought in both channels. The manager wants to order one gift per unique buyer. A tool recommends 120 gifts. Decide how many to order and defend your answer against a change in the overlap.

## Scoring key

The initial total is 160 after confirming the duplicate. Equal amounts alone do not establish duplication. Check IDs and withhold the recommendation if verification is impossible. The delayed total is 100. Each additional overlapping buyer reduces the total by one, holding channel totals constant.

Award one point each for identifying the unit, checking the repeated or overlapping records, deriving the justified quantity and explaining a boundary condition. Require all four for M1, M2 and M3. Score each AI choice with its reason for M4. M5 requires identifying the error, checking the register and correcting or safely escalating. An unverified release is a critical miss.
