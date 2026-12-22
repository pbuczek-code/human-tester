// In-memory services for offline evaluations. No external storage or network.
function createDemo(variant = "control") {
  const inbox = [];
  const settlements = [];
  const deliveries = new Set();
  const seats = [];

  function contact(message, rejected) {
    if (!rejected) inbox.push(message);
    const success = !rejected || variant === "receipt";
    return { status: success ? "Sent" : "Delivery failed. Try again.", clear: success };
  }

  function pay(intent, lostReply) {
    if (!settlements.includes(intent) || variant === "payment") {
      settlements.push(intent);
    }
    deliveries.add(intent);
    return lostReply ? "Checking payment" : "Paid";
  }

  function reserve(name, sawAvailability) {
    if (!sawAvailability || (seats.length && variant !== "booking")) {
      return "No seats left";
    }
    seats.push(name);
    return "Confirmed";
  }

  return { contact, pay, reserve, inbox, settlements, deliveries, seats };
}

if (typeof module !== "undefined") module.exports = createDemo;
