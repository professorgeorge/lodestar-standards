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

function rivergate(returns, successes, hold) {
  if (![returns, successes].every(Number.isInteger) || returns > 6 || successes > returns || successes < 0) {
    throw new RangeError("Only six follow-ups are outstanding.");
  }
  const retention = checkRate(36, 30 + returns, 24 + successes, 75, 90);
  const transfer = checkRate(40, 34 + returns, 27 + successes, 75, 90);
  const results = [retention.rating, transfer.rating];
  let outcome, explanation;
  if (hold) {
    outcome = "Protective hold";
    explanation = "A credible report of an automated block on progression takes priority. Restore a safe route and arrange independent human review.";
  } else if (results.includes("Not met")) {
    outcome = "Improvement required";
    explanation = "Even if every remaining learner met the rubric, the cohort would fall short. Revisit the instruction and schedule a new check.";
  } else if (results.includes("Unknown")) {
    outcome = "Insufficient evidence";
    const need = 3 - successes;
    explanation = "The results leave the claim open. " + (need === 1 ? "One more successful return would" : need + " more successful returns would") +
      " bring both lower bounds to 75% and meet the coverage rule.";
  } else {
    outcome = "Supported";
    explanation = "Both rates meet the rule. Peers could support this cohort’s claim after confirming the other criteria, scope and review dates.";
  }
  return {retention, transfer, outcome, explanation};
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
    const record = rivergate(n, k, element("hold").checked);
    for (const metric of ["retention", "transfer"]) {
      const {met, observed, eligible, missing} = record[metric];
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
