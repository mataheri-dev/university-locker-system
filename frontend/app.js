"use strict";
const el = id => document.getElementById(id);
let token, sites, pending;
const errors = {
  UNAUTHENTICATED: "Check your sign-in details or sign in again.",
  FORBIDDEN: "This action requires an authorized student account.",
  INVALID_RESERVATION_INTERVAL: "Choose a future time within seven days and inside opening hours.",
  RESERVATION_DURATION_OUT_OF_POLICY: "That duration is outside the current campus policy.",
  STUDENT_RESERVATION_CONFLICT: "This time overlaps one of your reservations.",
  RESERVATION_NOT_CANCELLABLE: "Only confirmed bookings before their start can be cancelled.",
  NO_LOCKER_AVAILABLE: "No lockers remain for that time. Try a different start or location.",
  RESERVATION_POLICY_UNAVAILABLE: "Bookings are paused while the campus policy is checked."
};
function message(text, error = false) {
  el("message").textContent = text;
  el("message").hidden = !text;
  el("message").classList.toggle("error", error);
}
async function request(path, data, key) {
  const headers = {};
  if (token) headers.Authorization = "Bearer " + token;
  if (key) headers["Idempotency-Key"] = key;
  if (data) headers["Content-Type"] = "application/json";
  const response = await fetch("/api" + path, {headers, method: data ? "POST" : "GET",
    body: data ? JSON.stringify(data) : undefined});
  const result = await response.json();
  if (response.status === 401 && token) location.reload();
  if (!response.ok) throw new Error(errors[result.code] || "Request failed. Refresh and try again.");
  return result;
}
function action(id, handler) {
  const target = el(id);
  target.addEventListener(target.tagName === "FORM" ? "submit" : "click", async event => {
    event.preventDefault();
    const button = event.submitter || target;
    button.disabled = true;
    message("");
    try { await handler(); }
    catch (error) { message(error.message, true); }
    finally { button.disabled = false; }
  });
}
function clearCheck() {
  pending = null;
  el("capacity").textContent = "";
  el("reserve").hidden = true;
}
function initTime() {
  const soon = new Date(Date.now() + 15 * 60000);
  el("zone").textContent = "(" + Intl.DateTimeFormat().resolvedOptions().timeZone + ")";
  el("start").value = new Date(+soon - soon.getTimezoneOffset() * 60000).toISOString().slice(0,16);
  for (let minutes = 60; minutes <= 1440; minutes += 30) {
    const label = Math.floor(minutes / 60) + " hr" + (minutes % 60 ? " 30 min" : "");
    el("duration").add(new Option(label, "PT" + minutes + "M"));
  }
}
function selection() {
  return {locationId: el("location").value, duration: el("duration").value,
          startAt: new Date(el("start").value).toISOString()};
}
async function refresh() {
  const {items} = await request("/reservations");
  el("list").replaceChildren();
  if (!items.length) el("list").textContent = "You haven’t booked a locker yet.";
  for (const item of items) {
    const card = document.createElement("article");
    card.className = "card " + item.status.toLowerCase();
    const heading = document.createElement("b");
    heading.textContent = sites.get(item.locationId) + " · " + item.assignedLocker.lockerNumber;
    const time = document.createElement("p");
    time.textContent = new Date(item.startAt).toLocaleString() + " – " + new Date(item.endAt).toLocaleString();
    const state = document.createElement("p");
    state.textContent = item.status;
    card.append(heading, time, state);
    el("list").append(card);
    if (item.status === "CONFIRMED" && Date.parse(item.startAt) > Date.now()) {
      const cancel = document.createElement("button");
      cancel.className = "link";
      cancel.id = "cancel-" + item.reservationId;
      cancel.textContent = "Cancel reservation";
      card.append(cancel);
      action(cancel.id, async () => {
        if (!confirm("Cancel this reservation?")) return;
        await request("/reservations/" + item.reservationId + "/cancellation", {});
        clearCheck();
        message("Reservation cancelled.");
        await refresh();
      });
    }
  }
}
action("login", async () => {
  const login = await request("/demo/login", {username: el("name").value, password: el("password").value});
  el("password").value = "";
  token = login.access_token;
  const profile = await request("/me");
  if (profile.role !== "Student") {
    token = null;
    throw new Error(errors.FORBIDDEN);
  }
  sites = new Map((await request("/locations")).items.map(site => [site.locationId, site.name]));
  el("location").replaceChildren(...Array.from(sites, ([id, name]) => new Option(name, id)));
  el("who").textContent = profile.name;
  el("welcome").hidden = true;
  el("dashboard").hidden = el("leave").hidden = false;
  initTime();
  await refresh();
});
action("leave", () => location.reload());
action("refresh", refresh);
el("booking").addEventListener("input", clearCheck);
action("booking", async () => {
  clearCheck();
  const data = selection();
  const query = new URLSearchParams({startAt:data.startAt, duration:data.duration});
  const result = await request("/locations/" + data.locationId + "/availability?" + query);
  if (JSON.stringify(data) !== JSON.stringify(selection())) return;
  const count = result.availableLockerCount;
  el("capacity").textContent = count + (count === 1 ? " locker available" : " lockers available");
  if (count) {
    pending = {data, key: crypto.randomUUID()};
    el("reserve").hidden = false;
  }
});
action("reserve", async () => {
  if (!pending) return;
  const result = await request("/reservations", pending.data, pending.key);
  clearCheck();
  message("Confirmed · Your locker is " + result.assignedLocker.lockerNumber + ".");
  await refresh();
});
