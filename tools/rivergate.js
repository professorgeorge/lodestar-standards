/* Rivergate is a fictional training case. These functions never rate a real program. */
"use strict";

function checkRate(eligible, observed, met, target, coverage) {
  if (![eligible, observed, met, target, coverage].every(Number.isSafeInteger) ||
      eligible < observed || observed < met || met < 0 ||
      target < 0 || target > 100 || coverage < 0 || coverage > 100) {
    throw new RangeError("Use ordered whole counts and whole percentages from 0 to 100.");
  }
  const missing = eligible - observed;
  let rating = "Unknown";
  if (observed > 0) {
    if ((met + missing) * 100 < eligible * target) rating = "Not met";
    else if (observed * 100 >= eligible * coverage && met * 100 >= eligible * target) rating = "Met";
  }
  return {eligible, observed, met, missing, rating};
}

function rivergate(returns, successes, hold, missedCorrection = 1) {
  if (![returns, successes, missedCorrection].every(Number.isInteger) ||
      returns > 6 || successes > returns || successes < 0 ||
      missedCorrection < 0 || missedCorrection > 6 || typeof hold !== "boolean") {
    throw new RangeError("Use whole counts within the case bounds and a boolean hold.");
  }
  const retention = checkRate(36, 30 + returns, 24 + successes, 75, 90);
  const transfer = checkRate(40, 34 + returns, 27 + successes, 75, 90);
  // All six absent learners already passed the other components. Each
  // correction miss outside the original 24 overlaps an existing shortfall.
  const joint = checkRate(40, 34 + returns, 24 - missedCorrection + successes, 65, 90);
  const delayed = [retention.rating, transfer.rating];
  let outcome, explanation;
  if (hold) {
    outcome = "Protective hold";
    explanation = "Give the student a way to continue while an independent reviewer investigates the block. Put the decision on hold, whatever the class scores show.";
  } else if (delayed.includes("Not met") || joint.rating === "Not met") {
    outcome = "Improvement required";
    explanation = joint.rating === "Not met"
      ? "Even if everyone still absent passes, fewer than 26 students will have passed every step. Find out where students struggled, teach that step again and reassess."
      : "Even if everyone still absent passes, Rivergate will miss a follow-up target. Review the difficult steps with students and try a new exercise.";
  } else if (delayed.includes("Unknown") || joint.rating === "Unknown") {
    outcome = "Insufficient evidence";
    const need = Math.max(3, 2 + missedCorrection) - successes;
    explanation = (need === 1 ? "One more student needs" : need + " more students need") +
      " to return and pass for Rivergate to meet all three targets. Check why students missed the exercise and offer a time they can attend.";
  } else {
    outcome = "Supported";
    explanation = "Enough students came back and passed to meet all three targets. Reviewers still need to check the other criteria. This result applies only to this group and these tasks.";
  }
  return {retention, transfer, joint, outcome, explanation};
}

if (typeof module !== "undefined") module.exports = {checkRate, rivergate};

if (typeof document !== "undefined") {
  const element = id => document.getElementById(id);
  const pct = (k, n) => Number((100 * k / n).toFixed(1)) + "%";
  function paint() {
    const n = element("returns").valueAsNumber;
    element("successes").max = n;
    const k = element("successes").valueAsNumber;
    element("n").textContent = n;
    element("k").textContent = k;
    const misses = element("misses").valueAsNumber;
    element("miss").textContent = misses;
    const record = rivergate(n, k, element("hold").checked, misses);
    for (const metric of ["retention", "transfer", "joint"]) {
      const {met, observed, eligible, missing} = record[metric];
      element(metric + "-rating").textContent = record[metric].rating;
      element(metric + "-count").textContent = met + " of " + observed + " (" + pct(met, observed) + ")";
      element(metric + "-coverage").textContent = pct(observed, eligible);
      element(metric + "-bounds").textContent = pct(met, eligible) + " to " + pct(met + missing, eligible);
    }
    element("finding").textContent = record.outcome;
    element("reason").textContent = record.explanation;
  }
  const form = element("case");
  form.addEventListener("input", paint);
  form.addEventListener("reset", () => setTimeout(paint, 0));
  paint();
  form.hidden = false;
}
