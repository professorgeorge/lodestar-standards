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
