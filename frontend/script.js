const API_URL = "http://localhost:8000/api/entries";

const form = document.getElementById("entryForm");
const titleInput = document.getElementById("title");
const typeInput = document.getElementById("entryType");
const categoryInput = document.getElementById("category");
const amountInput = document.getElementById("amount");
const filterSelect = document.getElementById("filterCategory");
const listEl = document.getElementById("entriesList");
const errorBox = document.getElementById("errorBox");

const totalExpenseEl = document.getElementById("totalExpense");
const totalSavingEl = document.getElementById("totalSaving");
const netBalanceEl = document.getElementById("netBalance");

function escapeText(value) {
  const span = document.createElement("span");
  span.textContent = value;
  return span.innerHTML;
}

async function loadEntries() {
  errorBox.textContent = "";
  const cat = encodeURIComponent(filterSelect.value);
  try {
    const res = await fetch(`${API_URL}?category=${cat}`);
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Data load nahi ho paya");

    totalExpenseEl.textContent = `₹${data.summary.total_expense}`;
    totalSavingEl.textContent = `₹${data.summary.total_saving}`;
    netBalanceEl.textContent = `₹${data.summary.balance}`;

    renderEntries(data.entries || []);
  } catch (err) {
    errorBox.textContent = err.message;
  }
}

function renderEntries(entries) {
  listEl.innerHTML = "";
  if (entries.length === 0) {
    listEl.innerHTML = `<li class="card">Koi entry nahi mili.</li>`;
    return;
  }

  entries.forEach((item) => {
    const li = document.createElement("li");
    li.className = "list-item";
    const sign = item.entry_type === "saving" ? "+" : "-";

    li.innerHTML = `
      <div>
        <strong>${escapeText(item.title)}</strong>
        <div class="meta">Category: ${escapeText(item.category)} | Type: ${escapeText(item.entry_type)}</div>
      </div>
      <div style="display:flex;align-items:center;gap:10px;">
        <strong>${sign}₹${item.amount}</strong>
        <button type="button" onclick="deleteEntry(${item.id})">Delete</button>
      </div>
    `;
    listEl.appendChild(li);
  });
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.textContent = "";

  const payload = {
    title: titleInput.value.trim(),
    entry_type: typeInput.value,
    category: categoryInput.value,
    amount: Number(amountInput.value),
  };

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();

    if (!res.ok) {
      errorBox.textContent = data.detail || "Galat input";
      return;
    }

    form.reset();
    await loadEntries();
  } catch {
    errorBox.textContent = "Backend server (port 8000) se connect nahi ho pa raha";
  }
});

async function deleteEntry(id) {
  errorBox.textContent = "";
  try {
    const res = await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Delete nahi ho paya");
    await loadEntries();
  } catch (err) {
    errorBox.textContent = err.message;
  }
}

filterSelect.addEventListener("change", loadEntries);
loadEntries();