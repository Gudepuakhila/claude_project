// Filter state lives in the URL query string (architecture: state store).
// Debounced requests; responses for superseded states are ignored.
const DEBOUNCE_MS = 250;
const AMENITY_LABELS = { wifi: "Free WiFi", breakfast: "Breakfast included", internet: "Internet included" };
const TYPE_LABELS = { hotel: "Hotel", villa: "Villa", building: "Building" };

const state = { amenities: new Set(), types: new Set() };
let debounceTimer = null;
let latestRequestId = 0;

function readStateFromUrl() {
  const params = new URLSearchParams(window.location.search);
  state.amenities = new Set((params.get("amenities") || "").split(",").filter(Boolean));
  state.types = new Set((params.get("types") || "").split(",").filter(Boolean));
}

function writeStateToUrl() {
  const params = new URLSearchParams();
  if (state.amenities.size) params.set("amenities", [...state.amenities].join(","));
  if (state.types.size) params.set("types", [...state.types].join(","));
  const query = params.toString();
  history.replaceState(null, "", query ? `?${query}` : window.location.pathname);
}

function syncCheckboxes() {
  document.querySelectorAll('input[name="amenities"]').forEach((box) => {
    box.checked = state.amenities.has(box.value);
  });
  document.querySelectorAll('input[name="types"]').forEach((box) => {
    box.checked = state.types.has(box.value);
  });
}

function anyFilterSelected() {
  return state.amenities.size > 0 || state.types.size > 0;
}

function renderControls() {
  document.getElementById("clear-filters").hidden = !anyFilterSelected();
}

function renderResults(payload) {
  const list = document.getElementById("results");
  list.innerHTML = "";
  payload.results.forEach((prop) => {
    const item = document.createElement("li");
    const amenityText = prop.amenities.map((a) => AMENITY_LABELS[a]).join(", ") || "No listed amenities";
    item.textContent = `${prop.name} (${TYPE_LABELS[prop.type]}): ${amenityText}`;
    list.appendChild(item);
  });
  document.getElementById("no-results").hidden = payload.count !== 0;
  document.getElementById("status").textContent = `${payload.count} result(s)`;
}

function clearResults() {
  document.getElementById("results").replaceChildren();
  document.getElementById("no-results").hidden = true;
}

async function fetchResults() {
  const requestId = ++latestRequestId;
  const params = new URLSearchParams();
  if (state.amenities.size) params.set("amenities", [...state.amenities].join(","));
  if (state.types.size) params.set("types", [...state.types].join(","));
  const status = document.getElementById("status");
  try {
    const response = await fetch(`/api/search?${params.toString()}`);
    const payload = await response.json();
    if (requestId !== latestRequestId) return; // superseded by a newer filter change
    if (!response.ok) {
      clearResults();
      status.textContent = payload.error;
      return;
    }
    renderResults(payload);
  } catch (error) {
    if (requestId !== latestRequestId) return;
    clearResults();
    status.textContent = "Could not load results. Check the connection and try again.";
  }
}

function scheduleUpdate() {
  latestRequestId += 1;
  renderControls();
  writeStateToUrl();
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(fetchResults, DEBOUNCE_MS);
}

function onCheckboxChange(event) {
  const box = event.target;
  const target = box.name === "amenities" ? state.amenities : state.types;
  if (box.checked) target.add(box.value);
  else target.delete(box.value);
  scheduleUpdate();
}

function clearFilters() {
  state.amenities.clear();
  state.types.clear();
  syncCheckboxes();
  scheduleUpdate();
}

document.querySelectorAll('input[name="amenities"], input[name="types"]').forEach((box) => {
  box.addEventListener("change", onCheckboxChange);
});
document.getElementById("clear-filters").addEventListener("click", clearFilters);

readStateFromUrl();
syncCheckboxes();
renderControls();
fetchResults();
