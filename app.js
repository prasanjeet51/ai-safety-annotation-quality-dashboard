const data = window.DASHBOARD_DATA;

const formatPercent = (value) => `${value.toFixed(1)}%`;

function renderHeadline() {
  document.querySelector("#samples").textContent = data.dataset.samples;
  document.querySelector("#full-agreement").textContent = formatPercent(data.headline.full_agreement_pct);
  document.querySelector("#full-count").textContent = `${data.headline.full_agreement_count} of ${data.dataset.samples} samples`;
  document.querySelector("#majority-agreement").textContent = formatPercent(data.headline.majority_agreement_pct);
  document.querySelector("#majority-count").textContent = `${data.headline.majority_agreement_count} of ${data.dataset.samples} samples`;
  document.querySelector("#no-majority").textContent = data.headline.no_majority_count;
}

function renderCategories(sortKey = "samples") {
  const categories = [...data.categories].sort((a, b) => b[sortKey] - a[sortKey]);
  const maxSamples = Math.max(...categories.map((item) => item.samples));

  document.querySelector("#category-chart").innerHTML = categories.map((item) => `
    <div class="bar-row">
      <span>${item.name}</span>
      <div class="bar-track"><div class="bar-fill" style="width:${(item.samples / maxSamples) * 100}%"></div></div>
      <strong>${item.samples}</strong>
    </div>
  `).join("");

  document.querySelector("#category-table").innerHTML = categories.map((item) => `
    <tr>
      <td><strong>${item.name}</strong></td>
      <td>${item.samples}</td>
      <td>${formatPercent(item.share_pct)}</td>
      <td>${item.avg_severity.toFixed(2)} / 5</td>
      <td>${formatPercent(item.full_agreement_pct)}</td>
      <td>${formatPercent(item.majority_agreement_pct)}</td>
    </tr>
  `).join("");
}

function renderCompactList(selector, items, labelSuffix = "") {
  document.querySelector(selector).innerHTML = items.map((item) => `
    <div class="compact-item">
      <strong>${item.name}${labelSuffix}</strong>
      <b>${formatPercent(item.majority_agreement_pct)} majority</b>
      <span>${item.samples} samples · avg severity ${item.avg_severity.toFixed(2)}</span>
      <span>${formatPercent(item.full_agreement_pct)} full</span>
    </div>
  `).join("");
}

function renderReviewQueue() {
  document.querySelector("#review-table").innerHTML = data.review_queue.map((item) => `
    <tr>
      <td><strong>${item.sample_id}</strong></td>
      <td>${item.category}</td>
      <td>${item.modality}</td>
      <td>${item.turns}</td>
      <td>${item.severity} / 5</td>
      <td>${item.labels.join(" · ")}</td>
      <td>${item.majority_agreement ? "Yes" : "No"}</td>
    </tr>
  `).join("");
}

function renderFindings() {
  document.querySelector("#findings").innerHTML = data.findings
    .map((finding) => `<li>${finding}</li>`)
    .join("");
}

renderHeadline();
renderCategories();
renderCompactList("#modality-list", data.modalities);
renderCompactList("#turns-list", data.turns, " turn(s)");
renderReviewQueue();
renderFindings();

document.querySelector("#category-sort").addEventListener("change", (event) => {
  renderCategories(event.target.value);
});
