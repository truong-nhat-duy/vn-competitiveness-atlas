// Dữ liệu thực tế từ 02. Trade_project (Harvard Atlas HS92 HS4, 2015-2024)
const YEARS = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024];

const SHARE_DATA = {
  A: [43.65, 52.06, 43.70, 56.10, 51.51, 45.26, 45.76, 35.41, 31.58, 29.69],
  B: [45.52, 37.04, 45.25, 33.15, 39.10, 45.43, 44.39, 56.04, 58.68, 58.67],
  C: [8.17, 9.12, 10.65, 10.42, 9.15, 8.67, 9.58, 8.32, 9.28, 11.40],
  D: [2.65, 1.78, 0.40, 0.33, 0.24, 0.64, 0.28, 0.24, 0.46, 0.24],
};

const COUNT_DATA = {
  A: [74, 75, 64, 74, 64, 54, 55, 55, 59, 43],
  B: [289, 289, 308, 310, 338, 341, 363, 384, 413, 359],
  C: [446, 452, 464, 450, 454, 450, 442, 429, 414, 418],
  D: [368, 358, 359, 359, 338, 332, 324, 328, 314, 340],
};

// Top 10 ứng viên Nhóm C từ ung_vien_kinh_te_thue.csv
const TOP_CANDIDATES = [
  { hs4: "9031", name: "Dụng cụ đo lường, kiểm tra", vnExp: 693.2, rca: 0.543, cog: 0.366, cagr: 0.0678, worldExp: 60848.3, score: 0.930 },
  { hs4: "8507", name: "Ắc quy điện", vnExp: 2405.5, rca: 0.843, cog: 0.311, cagr: 0.1581, worldExp: 132780.6, score: 0.919 },
  { hs4: "9025", name: "Hydrometers & thiết bị đo", vnExp: 134.7, rca: 0.759, cog: 0.308, cagr: 0.0714, worldExp: 8423.8, score: 0.895 },
  { hs4: "9021", name: "Dụng cụ chỉnh hình", vnExp: 977.5, rca: 0.617, cog: 0.325, cagr: 0.0533, worldExp: 73596.7, score: 0.872 },
  { hs4: "7318", name: "Ốc vít, bu-lông bằng thép", vnExp: 478.8, rca: 0.540, cog: 0.503, cagr: 0.0407, worldExp: 44912.1, score: 0.843 },
  { hs4: "3926", name: "Sản phẩm nhựa khác", vnExp: 1405.3, rca: 0.684, cog: 0.314, cagr: 0.0488, worldExp: 96866.7, score: 0.831 },
  { hs4: "9018", name: "Thiết bị y tế", vnExp: 2190.3, rca: 0.609, cog: 0.264, cagr: 0.0613, worldExp: 166557.4, score: 0.820 },
  { hs4: "8414", name: "Máy bơm, máy nén khí", vnExp: 1134.5, rca: 0.590, cog: 0.393, cagr: 0.0389, worldExp: 89662.9, score: 0.814 },
  { hs4: "8537", name: "Tủ bảng điện điều khiển", vnExp: 1135.7, rca: 0.582, cog: 0.238, cagr: 0.0695, worldExp: 90796.0, score: 0.802 },
  { hs4: "8481", name: "Van, vòi các loại", vnExp: 1218.5, rca: 0.538, cog: 0.379, cagr: 0.0369, worldExp: 105909.4, score: 0.779 },
];

// Tab switching
document.querySelectorAll(".tab-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
    document.querySelectorAll(".tab-content").forEach((t) => t.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(btn.dataset.tab).classList.add("active");
    setTimeout(() => Object.values(charts).forEach((c) => c && c.resize()), 50);
  });
});

const charts = {};

function initCharts() {
  charts.shares = echarts.init(document.getElementById("chart-shares"));
  charts.shares.setOption({
    tooltip: { trigger: "axis" },
    legend: { bottom: 0 },
    xAxis: { type: "category", data: YEARS },
    yAxis: { type: "value", max: 100, axisLabel: { formatter: "{value}%" } },
    series: [
      { name: "A - Lợi thế mạnh", type: "line", stack: "total", areaStyle: {}, data: SHARE_DATA.A, color: "#1f4e79" },
      { name: "B - Lợi thế vừa", type: "line", stack: "total", areaStyle: {}, data: SHARE_DATA.B, color: "#4f81bd" },
      { name: "C - Phức tạp, chưa lợi thế", type: "line", stack: "total", areaStyle: {}, data: SHARE_DATA.C, color: "#c0504d" },
      { name: "D - Ít/Không XK", type: "line", stack: "total", areaStyle: {}, data: SHARE_DATA.D, color: "#9bbb59" },
    ],
  });

  charts.counts = echarts.init(document.getElementById("chart-counts"));
  charts.counts.setOption({
    tooltip: { trigger: "axis" },
    legend: { bottom: 0 },
    xAxis: { type: "category", data: YEARS },
    yAxis: { type: "value" },
    series: [
      { name: "A - Lợi thế mạnh", type: "line", data: COUNT_DATA.A, color: "#1f4e79" },
      { name: "B - Lợi thế vừa", type: "line", data: COUNT_DATA.B, color: "#4f81bd" },
      { name: "C - Phức tạp, chưa lợi thế", type: "line", data: COUNT_DATA.C, color: "#c0504d" },
      { name: "D - Ít/Không XK", type: "line", data: COUNT_DATA.D, color: "#9bbb59" },
    ],
  });

  charts.bubble = echarts.init(document.getElementById("chart-bubble"));
  charts.bubble.setOption({
    tooltip: {
      formatter: (p) => `${p.data[3]} (${p.data[4]})<br/>COG: ${p.data[0]}<br/>CAGR TG: ${(p.data[1]).toFixed(1)}%<br/>VN XK: $${p.data[2]}M`,
    },
    xAxis: { name: "COG (Gần năng lực hiện có)", type: "value", min: 0.2, max: 0.55 },
    yAxis: { name: "CAGR Thế giới (%)", type: "value" },
    series: [{
      type: "scatter",
      symbolSize: (d) => Math.max(12, Math.sqrt(d[2]) * 0.9),
      data: TOP_CANDIDATES.map((c) => [c.cog, +(c.cagr * 100).toFixed(2), c.vnExp, c.name, c.hs4]),
      itemStyle: { color: "#0284c7", opacity: 0.8 },
    }],
  });

  charts.candidates = echarts.init(document.getElementById("chart-candidates"));
  charts.candidates.setOption({
    tooltip: { trigger: "axis" },
    grid: { left: 160, right: 20, top: 20, bottom: 30 },
    xAxis: { type: "value", min: 0.7, max: 1.0 },
    yAxis: { type: "category", data: [...TOP_CANDIDATES].reverse().map((c) => `${c.hs4} ${c.name}`) },
    series: [{
      type: "bar",
      data: [...TOP_CANDIDATES].reverse().map((c) => c.score),
      itemStyle: { color: "#1e3a8a" },
    }],
  });

  // Placeholder cho Tab 3 (chưa chạy pipeline VES x Vietfin)
  const renderPlaceholder = (id, msg) => {
    const el = document.getElementById(id);
    const ch = echarts.init(el);
    ch.setOption({
      title: { text: msg, left: "center", top: "center", textStyle: { color: "#64748b", fontSize: 13, fontWeight: "normal" } },
    });
    charts[id] = ch;
  };
  renderPlaceholder("chart-intl-compare", "Đang tải dữ liệu so sánh quốc tế...");
  renderPlaceholder("chart-asean-trend", "Đang tải quỹ đạo ASEAN...");
  renderPlaceholder("chart-regions", "[Chờ chạy lại 02_extract_ves_agg.R để nạp dữ liệu VES 6 vùng]");
  renderPlaceholder("chart-vietfin", "[Đang tải dữ liệu Vietfin...]");

  // Tự động nạp atlas_bundle.json
  fetch("data/atlas_bundle.json")
    .then((r) => (r.ok ? r.json() : null))
    .then((bundle) => {
      if (!bundle || !bundle.sources) return;

      // Tab 1: So sánh Quốc tế & ASEAN từ intl_benchmarks (hoặc atlas_intl)
      const intl = bundle.sources.intl_benchmarks || bundle.sources.atlas_intl;
      if (intl && intl.length) {
        const yMax = Math.max(...intl.map((d) => d.year));
        const latest = intl.filter((d) => d.year === yMax);
        const colors = { Target: "#dc2626", ASEAN: "#0284c7", Asia: "#0f766e", Global: "#64748b" };

        charts["chart-intl-compare"].setOption({
          title: { show: false },
          tooltip: {
            formatter: (p) => `${p.data[3]} (${p.data[4]})<br/>Sản phẩm RCA≥1: ${p.data[0]}<br/>PCI TB (RCA≥1): ${p.data[1]}<br/>XK: $${(p.data[2] / 1e9).toFixed(1)} tỷ`,
          },
          xAxis: { name: "Số sản phẩm RCA ≥ 1", type: "value" },
          yAxis: { name: "Độ phức tạp TB (PCI)", type: "value" },
          series: [{
            type: "scatter",
            symbolSize: (d) => Math.max(12, Math.sqrt(d[2] / 1e9) * 1.4),
            data: latest.map((d) => [
              d.n_rca_ge_1,
              +(d.weighted_pci_rca ?? d.mean_pci_rca ?? 0).toFixed(3),
              d.total_export_usd,
              d.countryName,
              d.regionGroup,
            ]),
            itemStyle: { color: (p) => colors[p.data[4]] || "#475569", opacity: 0.85 },
            label: { show: true, position: "top", formatter: (p) => p.data[3], fontSize: 10 },
          }],
        }, true);

        const aseanList = ["Việt Nam", "Thái Lan", "Malaysia", "Indonesia", "Philippines", "Singapore"];
        const yrs = [...new Set(intl.map((d) => d.year))].sort((a, b) => a - b);
        charts["chart-asean-trend"].setOption({
          title: { show: false },
          tooltip: { trigger: "axis" },
          legend: { bottom: 0 },
          xAxis: { type: "category", data: yrs },
          yAxis: { type: "value", name: "Tỷ USD" },
          series: aseanList.map((name) => ({
            name,
            type: "line",
            lineStyle: { width: name === "Việt Nam" ? 3 : 1.8 },
            data: yrs.map((y) => {
              const row = intl.find((r) => r.countryName === name && r.year === y);
              return row ? +(row.total_export_usd / 1e9).toFixed(1) : null;
            }),
          })),
        }, true);
      }

      if (bundle.sources.ves_regions && bundle.sources.ves_regions.length) {
        const rows = bundle.sources.ves_regions;
        const latestYear = Math.max(...rows.map((d) => d.year));
        const latest = rows.filter((d) => d.year === latestYear);
        charts["chart-regions"].setOption({
          title: { show: false },
          tooltip: { trigger: "axis" },
          legend: { bottom: 0 },
          grid: { left: 150, right: 20, top: 20, bottom: 40 },
          xAxis: { type: "value", name: "Số DN" },
          yAxis: { type: "category", data: latest.map((d) => d.region) },
          series: [
            { name: "Tổng DN", type: "bar", data: latest.map((d) => d.n_firms), itemStyle: { color: "#1e3a8a" } },
            { name: "DN FDI", type: "bar", data: latest.map((d) => d.n_fdi), itemStyle: { color: "#0284c7" } },
          ],
        }, true);
      }
      if (bundle.sources.vietfin_sectors && bundle.sources.vietfin_sectors.length) {
        const secMap = {};
        bundle.sources.vietfin_sectors.forEach((r) => {
          const s = r.sector || "Khác";
          secMap[s] = (secMap[s] || 0) + (r.n_listed || 0);
        });
        const entries = Object.entries(secMap).sort((a, b) => a[1] - b[1]);
        charts["chart-vietfin"].setOption({
          title: { show: false },
          tooltip: { trigger: "axis" },
          grid: { left: 160, right: 20, top: 20, bottom: 30 },
          xAxis: { type: "value", name: "Số DN niêm yết" },
          yAxis: { type: "category", data: entries.map((e) => e[0]) },
          series: [{ type: "bar", data: entries.map((e) => e[1]), itemStyle: { color: "#0f766e" } }],
        }, true);
      }

      const econEl = document.getElementById("econometrics-panel");
      if (econEl) {
        const econ = bundle.sources.econometrics;
        if (!econ || (!econ.model_diversification_hs4 && !econ.model_regional_spillover_ves)) {
          econEl.textContent = "[Chưa có kết quả hồi quy — chạy scripts/run_all.ps1 để cập nhật 05_econometrics.R]";
        } else {
          const fmtTable = (title, rows) => !rows || !rows.length ? "" : `
            <h4 style="margin:10px 0 6px;color:#1e3a8a">${title} (N = ${rows[0].n_obs ?? "?"})</h4>
            <table class="data-table"><thead><tr><th>Biến</th><th>Hệ số</th><th>SE</th><th>t-stat</th><th>p-value</th></tr></thead>
            <tbody>${rows.map((r) => `<tr><td>${r.term}</td><td>${(+r.Estimate).toFixed(4)}</td><td>${(+r["Std. Error"]).toFixed(4)}</td><td>${(+r["t value"]).toFixed(2)}</td><td>${(+r["Pr(>|t|)"]).toFixed(4)}</td></tr>`).join("")}</tbody></table>`;
          econEl.innerHTML = fmtTable("Mô hình 1: Đa dạng hóa Product Space (HS4 × Year)", econ.model_diversification_hs4)
            + fmtTable("Mô hình 2: Lan tỏa FDI & Kết tụ vùng (VSIC2 × Region × Year)", econ.model_regional_spillover_ves);
        }
      }
    })
    .catch(() => {});
}

function renderTable(filterText = "") {
  const q = filterText.trim().toLowerCase();
  const list = q ? TOP_CANDIDATES.filter((c) => c.hs4.includes(q) || c.name.toLowerCase().includes(q)) : TOP_CANDIDATES;
  const tbody = document.querySelector("#candidates-table tbody");
  tbody.innerHTML = list.map((c) => `
    <tr>
      <td><strong>${c.hs4}</strong></td>
      <td>${c.name}</td>
      <td>${c.vnExp.toLocaleString("vi-VN")}</td>
      <td>${c.rca.toFixed(3)}</td>
      <td>${c.cog.toFixed(3)}</td>
      <td>${(c.cagr * 100).toFixed(2)}%</td>
      <td>${c.worldExp.toLocaleString("vi-VN")}</td>
      <td><strong>${c.score.toFixed(3)}</strong></td>
    </tr>
  `).join("");
}

document.getElementById("cand-search")?.addEventListener("input", (e) => renderTable(e.target.value));
window.addEventListener("resize", () => Object.values(charts).forEach((c) => c && c.resize()));

initCharts();
renderTable();
