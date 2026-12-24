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
    explanation = "Restore a safe route and arrange immediate independent review. High performance cannot remove the risk.";
  } else if (delayed.includes("Not met") || joint.rating === "Not met") {
    outcome = "Improvement required";
    explanation = joint.rating === "Not met"
      ? "Even if every remaining learner succeeds, fewer than 26 of 40 can meet the whole promise. Revisit the instruction and schedule a fresh check."
      : "Even with successful returns, a delayed measure would miss its target. Revisit the instruction and schedule a fresh check.";
  } else if (delayed.includes("Unknown") || joint.rating === "Unknown") {
    outcome = "Insufficient evidence";
    const need = Math.max(3, 2 + missedCorrection) - successes;
    explanation = (need === 1 ? "One more successful return" : need + " more successful returns") +
      " would satisfy all three rate and coverage rules. Verify accessibility and the linked work.";
  } else {
    outcome = "Supported";
    explanation = "The delayed and joint requirements hold. Peers must verify the other criteria before supporting this scoped learning claim.";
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
