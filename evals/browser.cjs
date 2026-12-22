// Optional browser regression run. Requires Playwright and a Chromium browser.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const { pathToFileURL } = require("node:url");
const path = require("node:path");

async function run() {
  const browser = await chromium.launch({ channel: process.env.BROWSER_CHANNEL || undefined });
  try {
    for (const variant of ["control", "receipt", "payment", "booking"]) {
      const page = await browser.newPage({ viewport: { width: 360, height: 800 }, offline: true });
      page.setDefaultTimeout(4000);
      const errors = [];
      page.on("pageerror", error => errors.push(error.message));
      await page.goto(pathToFileURL(path.join(__dirname, "demo.html")).href + "#" + variant);
      const read = selector => page.locator(selector).textContent();
      const click = selector => page.locator(selector).click();
      const message = "Can O’Connor attend in Łódź?";
      await page.fill("textarea", message);
      await page.check("#reject");
      await page.press("textarea", "Tab");
      await page.keyboard.press("Tab");
      await page.keyboard.press("Enter");
      assert.equal(await read("#receipt"), variant === "receipt" ? "Sent" : "Delivery failed. Try again.");
      assert.equal(await page.inputValue("textarea"), variant === "receipt" ? "" : message);
      assert.match(await read("#records"), /Inbox 0/);
      await page.uncheck("#reject");
      await page.fill("textarea", message);
      await click("form button");
      assert.match(await read("#records"), /Inbox 1/);

      await page.check("#lost");
      await click("#pay");
      assert.equal(await read("#payment"), "Checking payment");
      assert.match(await read("#records"), /Charges 1, Deliveries 1/);
      await page.uncheck("#lost");
      await click("#pay");
      assert.equal(await read("#payment"), "Paid");
      await click("#new");
      await click("#pay");
      await click("#alex");
      await click("#sam");
      const charges = variant === "payment" ? 3 : 2;
      const seats = variant === "booking" ? 2 : 1;
      assert.equal(await read("#records"), `Inbox 1, Charges ${charges}, Deliveries 2, Seats ${seats}`);
      assert.deepEqual(errors, []);
      console.log(variant, await read("#records"));
      await page.close();
    }
  } finally {
    await browser.close();
  }
}

run().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
