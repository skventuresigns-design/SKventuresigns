(function () {
  "use strict";

  const STORAGE_KEY = "sk_rental_agreements_v1";
  const SYNC_URL_KEY = "sk_rental_sync_url";
  const OWNER_NAME = "S & K Ventures, Inc dba S & K Venture Signs";

  // The top of the letterhead is the S & K Venture Signs logo image from the main website.
  // CSS crops off the black rule on that image; the page draws its own rule under the address row.
  const LETTERHEAD_TOP_URL = "https://skventuresigns.com/images/S%26K-Sign-Black.png";
  const LETTERHEAD_SHIELD =
    '<svg class="letterhead-shield" viewBox="0 0 60 72" role="img" aria-label="S &amp; K Ventures shield">' +
      '<path d="M30 2 L56 10 V35 C56 53 44 64 30 70 C16 64 4 53 4 35 V10 Z" fill="#141414" stroke="#c99a1e" stroke-width="3"/>' +
      '<text x="30" y="39" text-anchor="middle" font-family="Georgia, serif" font-size="23" font-weight="bold" fill="#e2b02a">S&amp;K</text>' +
      '<text x="30" y="54" text-anchor="middle" font-family="Georgia, serif" font-size="9" font-weight="bold" fill="#e2b02a">VENTURES</text>' +
    '</svg>';
  const LETTERHEAD_HTML =
    '<div class="letterhead">' +
      '<div class="letterhead-top"><img src="' + LETTERHEAD_TOP_URL + '" alt="S &amp; K Venture Signs"></div>' +
      '<div class="letterhead-address">' +
        '<span>607 W Clark Ave, Effingham, IL 62401</span>' +
        LETTERHEAD_SHIELD +
        '<span>S &amp; K Ventures, Inc</span>' +
      '</div>' +
    '</div>';

  const FIELDS = [
    "agreementNo", "agreementDate", "eventName", "status",
    "renterName", "renterContact", "renterPhone", "renterEmail", "renterAddress",
    "rentalSite", "equipment", "termStart", "termEnd", "contentDeadline", "permits",
    "rentalCost", "payment", "paymentMethods", "gracePeriod", "lateFeePercent", "lateFeeDate",
    "deliveryStart", "deliveryEnd", "pickupStart", "pickupEnd",
    "power", "condition", "contentClause", "repairs"
  ];

  const DEFAULTS = {
    status: "Draft",
    equipment: "1 Double-Sided Sign and 1 Single-Sided Digital Sign on trailers.",
    contentDeadline: "Designs have been provided.",
    permits: "None Required",
    payment: "Invoiced upon signing; balance due at the end of the Event.",
    paymentMethods: "Check",
    gracePeriod: "Payment is due within 10 business days of the Event end.",
    lateFeePercent: "5",
    power: "Renter must provide power at the Site.",
    condition: "Renter will inspect signs at Setup. Signs must be returned in good condition, barring ordinary wear and tear.",
    contentClause: "Owner has approved content because none is illegal, discriminatory, or inciting.",
    repairs: "Renter must notify Owner immediately of any issues. The owner has the right to attempt repairs. If equipment fails through no fault of the Renter, a reimbursement or credit will be issued."
  };

  const INSURANCE_CLAUSES = [
    "Owner Coverage: Owner maintains insurance on the signs, provided the site is not altered/improved during the Event.",
    "Renter Coverage: Renter shall maintain Property and General Liability insurance for the Event.",
    "Indemnification: Renter agrees to defend and hold Owner harmless from claims, damages, or legal fees arising from Renter\u2019s use of the sign or negligence.",
    "Restrictions: No hazardous/explosive materials may be stored near signs. Renter may not pledge the signs as collateral or allow any liens to be filed against them."
  ];

  const LEGAL_CLAUSES = [
    "Governing Law: State of Illinois.",
    "Disputes: Resolved via mediation or binding arbitration (AAA rules).",
    "Entirety: This is the full agreement and remains in effect until the signs are returned to the Owner."
  ];

  const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  let agreements = [];
  let editingId = null;
  let previewId = null;
  let pendingPrint = false;
  let toastTimer = null;
  let syncUrl = localStorage.getItem(SYNC_URL_KEY) || "";
  let syncBusy = false;
  let currentSyncState = "local";

  const $ = (id) => document.getElementById(id);

  /* ---------- Storage ---------- */

  function load() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      const data = raw ? JSON.parse(raw) : [];
      agreements = Array.isArray(data) ? data : [];
    } catch (e) {
      agreements = [];
    }
  }

  function persist() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(agreements));
  }

  /* ---------- Helpers ---------- */

  function uid() {
    return "a" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  }

  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function todayISO() {
    const d = new Date();
    const m = String(d.getMonth() + 1).padStart(2, "0");
    const day = String(d.getDate()).padStart(2, "0");
    return d.getFullYear() + "-" + m + "-" + day;
  }

  function fmtDate(iso) {
    if (!iso) return "____________";
    const parts = String(iso).split("-").map(Number);
    if (parts.length !== 3 || !parts[0] || !parts[1] || !parts[2]) return "____________";
    const day = parts[2];
    let suffix = "th";
    if (day % 100 < 11 || day % 100 > 13) {
      suffix = ["th", "st", "nd", "rd"][day % 10] || "th";
    }
    return MONTHS[parts[1] - 1] + " " + day + suffix + ", " + parts[0];
  }

  function termDays(start, end) {
    if (!start || !end) return "";
    const ms = Date.parse(end) - Date.parse(start);
    if (isNaN(ms) || ms < 0) return "";
    return String(Math.round(ms / 86400000) + 1);
  }

  function money(value) {
    const n = Number(value);
    if (!isFinite(n) || value === "" || value == null) return "$0.00";
    return n.toLocaleString("en-US", { style: "currency", currency: "USD" });
  }

  function dateRange(a) {
    if (!a.termStart && !a.termEnd) return "—";
    return fmtDate(a.termStart) + " – " + fmtDate(a.termEnd);
  }

  function nextAgreementNo() {
    const year = new Date().getFullYear();
    let max = 0;
    agreements.forEach((a) => {
      const m = /-(\d+)\s*$/.exec(a.agreementNo || "");
      if (m) max = Math.max(max, parseInt(m[1], 10));
    });
    return "S&K-" + year + "-" + String(max + 1).padStart(3, "0");
  }

  function toast(message) {
    const el = $("toast");
    el.textContent = message;
    el.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("show"), 2400);
  }

  function showView(name) {
    ["list", "form", "preview"].forEach((v) => {
      $("view-" + v).hidden = v !== name;
    });
    $("nav-list").classList.toggle("active", name === "list");
    $("nav-new").classList.toggle("active", name === "form");
    window.scrollTo(0, 0);
  }

  /* ---------- List view ---------- */

  function renderList() {
    const query = ($("search").value || "").trim().toLowerCase();
    const rows = agreements
      .slice()
      .sort((a, b) => (b.updatedAt || "").localeCompare(a.updatedAt || ""))
      .filter((a) => {
        if (!query) return true;
        return [a.agreementNo, a.renterName, a.eventName, a.renterContact, a.status]
          .join(" ")
          .toLowerCase()
          .includes(query);
      });

    const body = $("agreements-body");
    body.innerHTML = rows
      .map((a) => {
        const status = a.status || "Draft";
        const pendingTag = a._pending && syncUrl ? '<span class="pending-tag">not synced</span>' : "";
        return (
          '<tr data-id="' + esc(a.id) + '">' +
            '<td class="cell-no" data-label="Agreement #">' + esc(a.agreementNo || "—") + "</td>" +
            '<td data-label="Renter"><strong>' + esc(a.renterName || "(no renter)") + "</strong></td>" +
            '<td data-label="Event">' + esc(a.eventName || "—") + "</td>" +
            '<td data-label="Term">' + esc(dateRange(a)) + "</td>" +
            '<td data-label="Cost">' + esc(money(a.rentalCost)) + "</td>" +
            '<td data-label="Status"><span class="status status-' + esc(status.toLowerCase()) + '">' + esc(status) + "</span>" + pendingTag + "</td>" +
            '<td class="actions">' +
              '<button type="button" class="btn small" data-action="edit">Edit</button>' +
              '<button type="button" class="btn small" data-action="preview">Preview / PDF</button>' +
              '<button type="button" class="btn small" data-action="duplicate">Duplicate</button>' +
              '<button type="button" class="btn small danger" data-action="delete">Delete</button>' +
            "</td>" +
          "</tr>"
        );
      })
      .join("");

    $("empty-state").hidden = rows.length > 0;
    $("agreements-table").hidden = rows.length === 0;
    if (rows.length === 0 && agreements.length > 0) {
      $("empty-state").querySelector("p strong").textContent = "No agreements match your search.";
    } else if (rows.length === 0) {
      $("empty-state").querySelector("p strong").textContent = "No agreements yet.";
    }
  }

  function handleTableClick(event) {
    const btn = event.target.closest("button[data-action]");
    if (!btn) return;
    const tr = btn.closest("tr");
    const id = tr && tr.dataset.id;
    const agreement = agreements.find((a) => a.id === id);
    if (!agreement) return;

    const action = btn.dataset.action;
    if (action === "edit") {
      openForm(agreement.id);
    } else if (action === "preview") {
      openPreview(agreement.id);
    } else if (action === "duplicate") {
      duplicateAgreement(agreement);
    } else if (action === "delete") {
      deleteAgreement(agreement);
    }
  }

  function duplicateAgreement(source) {
    const now = new Date().toISOString();
    const copy = Object.assign({}, source, {
      id: uid(),
      agreementNo: nextAgreementNo(),
      status: "Draft",
      createdAt: now,
      updatedAt: now,
      _pending: !!syncUrl
    });
    agreements.push(copy);
    persist();
    renderList();
    toast("Duplicated as " + copy.agreementNo);
    pushSave(copy);
  }

  function deleteAgreement(agreement) {
    const label = (agreement.renterName || "this agreement") + (agreement.agreementNo ? " (" + agreement.agreementNo + ")" : "");
    if (!window.confirm("Delete " + label + "? This cannot be undone.")) return;
    agreements = agreements.filter((a) => a.id !== agreement.id);
    persist();
    renderList();
    toast("Agreement deleted");
    if (syncUrl) {
      syncRequest("POST", { action: "delete", id: agreement.id })
        .then(() => setSyncState("ok"))
        .catch(() => {
          setSyncState("offline");
          toast("Deleted on this device. The Google Sheet could not be reached.");
        });
    }
  }

  /* ---------- Form view ---------- */

  function openForm(id) {
    editingId = id || null;
    const agreement = id ? agreements.find((a) => a.id === id) : null;

    FIELDS.forEach((field) => {
      const el = $(field);
      if (!el) return;
      if (agreement) {
        el.value = agreement[field] == null ? "" : agreement[field];
      } else {
        el.value = "";
      }
    });

    if (agreement) {
      $("form-title").textContent = "Edit Rental Agreement" + (agreement.agreementNo ? " — " + agreement.agreementNo : "");
    } else {
      $("form-title").textContent = "New Rental Agreement";
      FIELDS.forEach((field) => {
        if (DEFAULTS[field] != null) $(field).value = DEFAULTS[field];
      });
      $("agreementDate").value = todayISO();
      $("agreementNo").value = nextAgreementNo();
      $("status").value = "Draft";
    }
    updateTermDays();
    showView("form");
  }

  function updateTermDays() {
    const days = termDays($("termStart").value, $("termEnd").value);
    $("termDays").value = days ? days + (days === "1" ? " day" : " days") : "";
  }

  function collectForm() {
    const data = {};
    FIELDS.forEach((field) => {
      const el = $(field);
      data[field] = el ? el.value.trim() : "";
    });
    return data;
  }

  function validateForm() {
    const form = $("agreement-form");
    const required = ["agreementNo", "agreementDate", "eventName", "renterName", "rentalSite", "equipment", "termStart", "termEnd", "rentalCost"];
    for (const field of required) {
      const el = $(field);
      if (!el.value || !String(el.value).trim()) {
        el.focus();
        el.reportValidity();
        toast("Please fill in: " + labelFor(field));
        return false;
      }
    }
    const start = $("termStart").value;
    const end = $("termEnd").value;
    if (end < start) {
      $("termEnd").focus();
      toast("Event End must be on or after Event Start.");
      return false;
    }
    if (Number($("rentalCost").value) < 0) {
      $("rentalCost").focus();
      toast("Rental Cost cannot be negative.");
      return false;
    }
    return form.checkValidity();
  }

  function labelFor(field) {
    const label = document.querySelector('label input#' + field);
    if (label && label.firstChild && label.firstChild.textContent) {
      return label.firstChild.textContent.trim();
    }
    return field;
  }

  function saveForm(thenPrint) {
    if (!validateForm()) return;
    const data = collectForm();
    const now = new Date().toISOString();

    if (editingId) {
      const existing = agreements.find((a) => a.id === editingId);
      if (!existing) return;
      Object.assign(existing, data, { updatedAt: now, _pending: !!syncUrl });
      persist();
      pushSave(existing);
      toast("Agreement saved");
      if (thenPrint) {
        openPreview(existing.id, true);
      } else {
        renderList();
        showView("list");
      }
    } else {
      const created = Object.assign({ id: uid(), createdAt: now, updatedAt: now, _pending: !!syncUrl }, data);
      agreements.push(created);
      persist();
      editingId = created.id;
      pushSave(created);
      toast("Agreement saved");
      if (thenPrint) {
        openPreview(created.id, true);
      } else {
        renderList();
        showView("list");
      }
    }
  }

  /* ---------- Preview / PDF ---------- */

  function clauses(list) {
    return "<ul>" + list.map((c) => {
      const idx = c.indexOf(": ");
      if (idx > 0) {
        return "<li><strong>" + esc(c.slice(0, idx + 1)) + "</strong>" + esc(c.slice(idx + 1)) + "</li>";
      }
      return "<li>" + esc(c) + "</li>";
    }).join("") + "</ul>";
  }

  function bullet(label, value) {
    const text = value && String(value).trim() ? esc(value) : "____________";
    return "<li><strong>" + esc(label) + ":</strong> " + text + "</li>";
  }

  function buildAgreementHTML(a) {
    const contactBits = [];
    if (a.renterContact) contactBits.push("Contact: " + esc(a.renterContact));
    if (a.renterPhone) contactBits.push("Phone: " + esc(a.renterPhone));
    if (a.renterEmail) contactBits.push("Email: " + esc(a.renterEmail));
    if (a.renterAddress) contactBits.push("Address: " + esc(a.renterAddress));

    const days = termDays(a.termStart, a.termEnd);
    const termText = (days ? esc(days) + (days === "1" ? " Day" : " Days") + " " : "") +
      "(" + fmtDate(a.termStart) + " \u2013 " + fmtDate(a.termEnd) + ")";

    const latePct = a.lateFeePercent && String(a.lateFeePercent).trim() ? esc(a.lateFeePercent) + "% monthly fee" : "late fee";

    const deliveryText = "Owner will deliver both signs" +
      (a.deliveryStart || a.deliveryEnd
        ? " between " + fmtDate(a.deliveryStart) + " and " + fmtDate(a.deliveryEnd)
        : " between ____________ and ____________") + ".";
    const pickupText = "Signs will be picked up" +
      (a.pickupStart || a.pickupEnd
        ? " between " + fmtDate(a.pickupStart) + " and " + fmtDate(a.pickupEnd)
        : " between ____________ and ____________") + ".";

    return (
      LETTERHEAD_HTML +
      "<h1>Digital Sign Rental Agreement</h1>" +
      '<div class="doc-meta">' + esc(a.agreementNo || "") + (a.eventName ? " \u00b7 " + esc(a.eventName) : "") + "</div>" +

      "<p>This Agreement is entered into on <strong>" + fmtDate(a.agreementDate) + "</strong>, between <strong>" +
        esc(a.renterName || "____________") + '</strong> ("Renter") and <strong>' + esc(OWNER_NAME) + '</strong> ("Owner").</p>' +
      (contactBits.length ? '<p class="contact-line">' + contactBits.join(" &nbsp;|&nbsp; ") + "</p>" : "") +

      "<h2>1. Rental Details</h2><ul>" +
        bullet("Rental Site", a.rentalSite) +
        bullet("Equipment", a.equipment) +
        "<li><strong>Event Term:</strong> " + termText + "</li>" +
        bullet("Content Deadline", a.contentDeadline) +
        bullet("Permits", a.permits) +
      "</ul>" +

      "<h2>2. Financial Terms</h2><ul>" +
        "<li><strong>Rental Cost:</strong> " + esc(money(a.rentalCost)) + "</li>" +
        bullet("Payment", a.payment) +
        bullet("Payment Methods", a.paymentMethods) +
        bullet("Grace Period", a.gracePeriod) +
        "<li><strong>Late Fees:</strong> A <strong>" + latePct + "</strong> applies after <strong>" + fmtDate(a.lateFeeDate) + "</strong>.</li>" +
      "</ul>" +

      "<h2>3. Delivery &amp; Removal</h2><ul>" +
        "<li><strong>Delivery:</strong> " + deliveryText + "</li>" +
        "<li><strong>Pickup:</strong> " + pickupText + "</li>" +
      "</ul>" +

      "<h2>4. Operations &amp; Utilities</h2><ul>" +
        bullet("Power", a.power) +
        bullet("Condition", a.condition) +
        bullet("Content", a.contentClause) +
        bullet("Repairs", a.repairs) +
      "</ul>" +

      "<h2>5. Insurance &amp; Liability</h2>" + clauses(INSURANCE_CLAUSES) +

      "<h2>6. Cancellation Policy</h2><ul><li>Renter may cancel by phone or writing.</li></ul>" +

      "<h2>7. Legal</h2>" + clauses(LEGAL_CLAUSES) +

      '<div class="signatures">' +
        "<h2>Signatures</h2>" +
        '<div class="sig-row">' +
          '<div class="sig-block"><div class="sig-line"></div><div class="sig-label">' + esc(a.renterName || "Renter") + '</div></div>' +
          '<div class="sig-block" style="max-width:200px"><div class="sig-line"></div><div class="sig-label">Date</div></div>' +
        "</div>" +
        '<div class="sig-row">' +
          '<div class="sig-block"><div class="sig-line"></div><div class="sig-label">S &amp; K Venture Signs</div></div>' +
          '<div class="sig-block" style="max-width:200px"><div class="sig-line"></div><div class="sig-label">Date</div></div>' +
        "</div>" +
      "</div>"
    );
  }

  function openPreview(id, printAfter) {
    const agreement = agreements.find((a) => a.id === id);
    if (!agreement) return;
    previewId = id;
    pendingPrint = !!printAfter;
    $("sheet").innerHTML = buildAgreementHTML(agreement);
    showView("preview");
    if (pendingPrint) {
      pendingPrint = false;
      setTimeout(() => window.print(), 120);
    }
  }

  /* ---------- CSV / Backup ---------- */

  function csvCell(value) {
    const s = String(value == null ? "" : value);
    return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  }

  function exportCsv() {
    if (agreements.length === 0) {
      toast("No agreements to export");
      return;
    }
    const headers = ["Agreement #", "Agreement Date", "Event", "Renter", "Contact", "Phone", "Email", "Site", "Equipment", "Start", "End", "Days", "Cost", "Payment Methods", "Status"];
    const lines = [headers.map(csvCell).join(",")];
    agreements
      .slice()
      .sort((a, b) => (a.agreementNo || "").localeCompare(b.agreementNo || ""))
      .forEach((a) => {
        lines.push([
          a.agreementNo, a.agreementDate, a.eventName, a.renterName, a.renterContact, a.renterPhone, a.renterEmail,
          a.rentalSite, a.equipment, a.termStart, a.termEnd, termDays(a.termStart, a.termEnd), a.rentalCost, a.paymentMethods, a.status
        ].map(csvCell).join(","));
      });
    downloadFile("rental-agreements.csv", "\uFEFF" + lines.join("\r\n"), "text/csv;charset=utf-8");
    toast("CSV exported");
  }

  function exportBackup() {
    downloadFile(
      "rental-agreements-backup-" + todayISO() + ".json",
      JSON.stringify({ exportedAt: new Date().toISOString(), agreements: agreements }, null, 2),
      "application/json"
    );
    toast("Backup downloaded");
  }

  function downloadFile(name, content, type) {
    const blob = new Blob([content], { type: type });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = name;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function importBackup(event) {
    const file = event.target.files && event.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = function () {
      try {
        const parsed = JSON.parse(reader.result);
        const incoming = Array.isArray(parsed) ? parsed : parsed && parsed.agreements;
        if (!Array.isArray(incoming)) throw new Error("bad format");
        const clean = incoming.filter((a) => a && typeof a === "object").map((a) => Object.assign({}, a, {
          id: a.id || uid(),
          createdAt: a.createdAt || new Date().toISOString(),
          updatedAt: a.updatedAt || new Date().toISOString()
        }));
        if (clean.length === 0) {
          toast("No agreements found in that file");
          return;
        }
        if (!window.confirm("Restore " + clean.length + " agreement(s) from backup? Saving agreements with the same ID will replace the current copy.")) {
          return;
        }
        const map = new Map(agreements.map((a) => [a.id, a]));
        clean.forEach((a) => map.set(a.id, a));
        agreements = Array.from(map.values());
        persist();
        renderList();
        toast("Restored " + clean.length + " agreement(s)");
      } catch (err) {
        toast("Could not read that backup file");
      } finally {
        event.target.value = "";
      }
    };
    reader.readAsText(file);
  }

  /* ---------- Google Sheet sync ---------- */

  function normalizeAgreement(raw) {
    const a = {
      id: raw.id || uid(),
      createdAt: raw.createdAt || new Date().toISOString(),
      updatedAt: raw.updatedAt || new Date().toISOString(),
      _pending: false
    };
    FIELDS.forEach((f) => {
      a[f] = raw[f] == null ? "" : String(raw[f]);
    });
    return a;
  }

  function agreementForSync(a) {
    const out = { id: a.id, createdAt: a.createdAt, updatedAt: a.updatedAt };
    FIELDS.forEach((f) => {
      out[f] = a[f] == null ? "" : a[f];
    });
    return out;
  }

  function setSyncState(state) {
    currentSyncState = state;
    const dot = $("sync-dot");
    if (dot) dot.className = "sync-dot" + (state === "local" ? "" : " " + state);
    const labels = {
      local: "On this device",
      syncing: "Syncing…",
      ok: "Google Sheet connected",
      offline: "Offline — on device"
    };
    if ($("sync-label")) $("sync-label").textContent = labels[state] || labels.local;
    const status = $("sync-dialog-status");
    if (status) {
      status.textContent =
        state === "ok" ? "Connected. Agreements save to your Google Sheet and load back from it." :
        state === "offline" ? "Cannot reach the Google Sheet right now. Agreements save on this device and sync when you reconnect. Use Backup to keep a copy." :
        state === "syncing" ? "Syncing with the Google Sheet…" :
        "Not connected. Agreements are saved on this device only.";
    }
  }

  async function syncRequest(method, payload) {
    if (!syncUrl) throw new Error("No sync URL");
    let res;
    if (method === "GET") {
      const sep = syncUrl.indexOf("?") >= 0 ? "&" : "?";
      res = await fetch(syncUrl + sep + "action=list", { method: "GET", redirect: "follow" });
    } else {
      res = await fetch(syncUrl, {
        method: "POST",
        redirect: "follow",
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify(payload)
      });
    }
    const data = await res.json();
    if (!data || !data.ok) throw new Error((data && data.error) || "Sheet error");
    return data;
  }

  async function syncNow(silent) {
    if (!syncUrl || syncBusy) return;
    syncBusy = true;
    setSyncState("syncing");
    try {
      const pending = agreements.filter((a) => a._pending);
      for (const a of pending) {
        await syncRequest("POST", { action: "save", agreement: agreementForSync(a) });
        a._pending = false;
      }
      const data = await syncRequest("GET");
      if (Array.isArray(data.agreements)) {
        agreements = data.agreements.map(normalizeAgreement);
      }
      persist();
      renderList();
      setSyncState("ok");
      if (!silent) toast("Connected. " + agreements.length + " agreement(s) in the Google Sheet.");
    } catch (err) {
      persist();
      renderList();
      setSyncState("offline");
      if (!silent) toast("Could not reach the Google Sheet. Check the URL and your internet.");
    } finally {
      syncBusy = false;
    }
  }

  function pushSave(a) {
    if (!syncUrl) return;
    setSyncState("syncing");
    syncRequest("POST", { action: "save", agreement: agreementForSync(a) })
      .then(() => {
        a._pending = false;
        persist();
        setSyncState("ok");
        renderList();
      })
      .catch(() => {
        setSyncState("offline");
        toast("Saved on this device. It will sync when the Google Sheet is reachable.");
      });
  }

  function openSyncDialog() {
    $("sync-url-input").value = syncUrl;
    setSyncState(currentSyncState);
    $("dlg-sync").showModal();
  }

  function connectSheet() {
    const val = $("sync-url-input").value.trim();
    if (!val) {
      toast("Paste the Web App URL first.");
      return;
    }
    if (!/^https:\/\//.test(val)) {
      toast("The URL must start with https://");
      return;
    }
    syncUrl = val;
    localStorage.setItem(SYNC_URL_KEY, syncUrl);
    $("dlg-sync").close();
    syncNow(false);
  }

  function disconnectSheet() {
    if (!syncUrl) {
      $("dlg-sync").close();
      return;
    }
    syncUrl = "";
    localStorage.removeItem(SYNC_URL_KEY);
    agreements.forEach((a) => { a._pending = false; });
    persist();
    renderList();
    setSyncState("local");
    $("dlg-sync").close();
    toast("Disconnected. Agreements stay on this device.");
  }

  /* ---------- Wiring ---------- */

  function init() {
    load();
    renderList();
    showView("list");

    $("nav-list").addEventListener("click", () => {
      renderList();
      showView("list");
      if (syncUrl) syncNow(true);
    });
    $("nav-new").addEventListener("click", () => openForm(null));
    $("search").addEventListener("input", renderList);
    $("agreements-body").addEventListener("click", handleTableClick);

    $("btn-export-csv").addEventListener("click", exportCsv);
    $("btn-backup").addEventListener("click", exportBackup);
    $("input-restore").addEventListener("change", importBackup);

    $("btn-cancel").addEventListener("click", () => { renderList(); showView("list"); });
    $("agreement-form").addEventListener("submit", (e) => {
      e.preventDefault();
      saveForm(false);
    });
    $("btn-save-print").addEventListener("click", () => saveForm(true));
    $("termStart").addEventListener("input", updateTermDays);
    $("termEnd").addEventListener("input", updateTermDays);

    $("btn-preview-back").addEventListener("click", () => { renderList(); showView("list"); });
    $("btn-preview-edit").addEventListener("click", () => openForm(previewId));
    $("btn-print").addEventListener("click", () => window.print());

    $("btn-sync").addEventListener("click", openSyncDialog);
    $("btn-sync-close").addEventListener("click", () => $("dlg-sync").close());
    $("btn-sync-clear").addEventListener("click", disconnectSheet);
    $("btn-sync-connect").addEventListener("click", connectSheet);
    $("sync-url-input").addEventListener("keydown", (e) => {
      if (e.key === "Enter") { e.preventDefault(); connectSheet(); }
    });
    $("btn-help").addEventListener("click", () => $("dlg-help").showModal());
    $("btn-help-close").addEventListener("click", () => $("dlg-help").close());
    ["dlg-sync", "dlg-help"].forEach((id) => {
      $(id).addEventListener("click", (e) => {
        if (e.target === e.currentTarget) e.currentTarget.close();
      });
    });

    setSyncState("local");
    if (syncUrl) syncNow(true);
  }

  document.addEventListener("DOMContentLoaded", init);
})();
