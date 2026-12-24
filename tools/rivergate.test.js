"use strict";
const {test} = require("node:test");
const assert = require("node:assert/strict");
const {checkRate, rivergate} = require("./rivergate.js");

test("minimum rates handle no observations, limits and coverage independently", () => {
  assert.equal(checkRate(0, 0, 0, 75, 90).rating, "Unknown");
  assert.equal(checkRate(40, 0, 0, 75, 90).rating, "Unknown");
  assert.equal(checkRate(40, 36, 30, 75, 90).rating, "Met");
  assert.equal(checkRate(40, 35, 30, 75, 90).rating, "Unknown");
  assert.equal(checkRate(40, 36, 26, 75, 90).rating, "Unknown");
  assert.equal(checkRate(40, 35, 24, 75, 90).rating, "Not met");
  assert.equal(checkRate(10001, 10001, 7500, 75, 90).rating, "Not met");
});

test("reject impossible inputs", () => {
  for (const counts of [[40, 41, 30], [10, 5, 6], [10, 2.2, 1], [1, 1, -1]]) {
    assert.throws(() => checkRate(...counts, 75, 90), RangeError);
  }
  assert.throws(() => rivergate(7, 0, false), RangeError);
  assert.throws(() => rivergate(1, 2, false), RangeError);
});

test("the four calibration examples match the handbook", () => {
  const start = rivergate(0, 0, false);
  assert.equal(start.outcome, "Insufficient evidence");
  assert.equal(start.retention.met / start.retention.observed, 0.8);
  assert.equal(start.transfer.met, 27);
  assert.equal(rivergate(6, 6, true).outcome, "Protective hold");
  assert.equal(rivergate(6, 1, false).outcome, "Improvement required");
  assert.equal(rivergate(3, 3, false).outcome, "Supported");
});

test("all 28 return patterns, with and without a protective hold", () => {
  for (let n = 0; n <= 6; n++) {
    for (let k = 0; k <= n; k++) {
      const data = rivergate(n, k, false);
      assert.equal(data.retention.missing, 6 - n);
      assert.equal(data.transfer.observed, data.retention.observed + 4);
      assert.equal(data.transfer.met, data.retention.met + 3);
      const expected = k >= 3 ? "Supported" :
        k + 6 - n < 3 ? "Improvement required" : "Insufficient evidence";
      assert.equal(data.outcome, expected);
      assert.equal(rivergate(n, k, true).outcome, "Protective hold");
    }
  }
});

test("joint performance changes while the separate rates stay fixed", () => {
  const low = rivergate(3, 3, false, 6);
  const high = rivergate(3, 3, false, 0);
  assert.deepEqual(low.retention, high.retention);
  assert.deepEqual(low.transfer, high.transfer);
  assert.equal(low.joint.met, 21);
  assert.equal(high.joint.met, 27);
  assert.equal(low.outcome, "Improvement required");
  assert.equal(high.outcome, "Supported");
  for (const value of [7, -1, 0.5]) assert.throws(() => rivergate(0,0,false,value),RangeError);
});

test("all 392 Rivergate scenarios match linked learner records", () => {
  for (let n = 0; n <= 6; n++) for (let k = 0; k <= n; k++) {
    for (let missed = 0; missed <= 6; missed++) {
      const cohort = Array.from({length:40}, (_, i) => {
        // First 24 passed delayed, next six missed, next six initially absent.
        const delayed = i < 24 || (i >= 30 && i < 30 + k) || (i >= 36 && i < 39);
        const absent = i >= 30+n && i < 36;
        const correction = !(i < missed || (i >= 24 && i < 30 - missed));
        return {delayed, absent, initial:i<36, correction};
      });
      const both = cohort.filter(r=>r.delayed && r.initial && r.correction).length;
      const left = cohort.filter(r=>r.absent).length;
      assert.equal(cohort.filter(r=>r.correction).length,34);
      const record = rivergate(n,k,false,missed);
      assert.equal(record.joint.met,both);
      assert.equal(record.joint.missing,left);
      const goals = [cohort.filter(r=>r.initial && r.delayed).length - 27,
        cohort.filter(r=>r.delayed).length - 30, both - 26];
      const margin = Math.min(...goals);
      assert.equal(record.outcome, margin < -left ? "Improvement required" :
        margin < 0 || left>3 ? "Insufficient evidence" : "Supported");
      assert.equal(rivergate(n,k,true,missed).outcome,"Protective hold");
    }
  }
});
