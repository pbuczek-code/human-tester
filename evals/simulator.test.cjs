const test = require("node:test");
const assert = require("node:assert/strict");
const createDemo = require("./simulator.js");

test("a rejected message stays editable and a retry delivers once", () => {
  const app = createDemo();
  const draft = "Where is the venue?";
  assert.deepEqual(app.contact(draft, true), { status: "Delivery failed. Try again.", clear: false });
  assert.equal(app.inbox.length, 0);
  assert.equal(app.contact(draft, false).status, "Sent");
  assert.deepEqual(app.inbox, [draft]);
});

test("receipt variant shows a false success and clears the draft", () => {
  const app = createDemo("receipt");
  assert.deepEqual(app.contact("Question", true), { status: "Sent", clear: true });
  assert.equal(app.inbox.length, 0);
});

test("a retry and an intentional second purchase have distinct effects", () => {
  for (const variant of ["control", "payment"]) {
    const app = createDemo(variant);
    assert.equal(app.pay(1, true), "Checking payment");
    assert.deepEqual(app.settlements, [1]);
    assert.equal(app.pay(1, false), "Paid");
    app.pay(2, false);
    assert.deepEqual(app.settlements, variant === "payment" ? [1, 1, 2] : [1, 2]);
    assert.deepEqual([...app.deliveries], [1, 2]);
  }
});

test("two stale availability views compete for the last seat", () => {
  for (const variant of ["control", "booking"]) {
    const app = createDemo(variant);
    assert.equal(app.reserve("Alex", true), "Confirmed");
    assert.equal(app.reserve("Sam", true), variant === "booking" ? "Confirmed" : "No seats left");
    assert.equal(app.seats.length, variant === "booking" ? 2 : 1);
  }
});
