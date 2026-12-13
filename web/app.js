// Theme, Language & Image Visibility Controls
const htmlEl = document.documentElement;
const bvi = document.getElementById("bvi");
const ben = document.getElementById("ben");
const bth = document.getElementById("bth");
const bimg = document.getElementById("bimg");

function setLang(lang) {
  htmlEl.setAttribute("lang", lang);
  bvi?.classList.toggle("on", lang === "vi");
  ben?.classList.toggle("on", lang === "en");
  try { localStorage.setItem("vca_lang", lang); } catch {}
}
bvi?.addEventListener("click", () => setLang("vi"));
ben?.addEventListener("click", () => setLang("en"));

bth?.addEventListener("click", () => {
  const cur = htmlEl.getAttribute("data-theme");
  const next = cur === "dark" ? "light" : "dark";
  htmlEl.setAttribute("data-theme", next);
  try { localStorage.setItem("vca_theme", next); } catch {}
  applyChartTheme();
});

function setImageVisibility(show) {
  document.body.classList.toggle("hide-images", !show);
  bimg?.classList.toggle("on", show);
  if (bimg) {
    bimg.setAttribute("aria-label", show ? "Hide Images" : "Show Images");
    bimg.title = show ? "Ẩn hình ảnh / Hide images" : "Hiện hình ảnh / Show images";
  }
  try { localStorage.setItem("vca_show_img", show ? "1" : "0"); } catch {}
}

bimg?.addEventListener("click", () => {
  const isHidden = document.body.classList.contains("hide-images");
  setImageVisibility(isHidden);
});

function isDarkTheme() {
  const t = htmlEl.getAttribute("data-theme");
  if (t === "dark") return true;
  if (t === "light") return false;
  return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
}

function applyChartTheme() {
  const dark = isDarkTheme();
  const fg = dark ? "#e2e8f0" : "#1e293b";
  const line = dark ? "#334155" : "#e2e8f0";
  Object.values(charts).forEach((ch) => {
    if (!ch || typeof ch.setOption !== "function") return;
    ch.setOption({
      textStyle: { color: fg },
      legend: { textStyle: { color: fg } },
      xAxis: { axisLabel: { color: fg }, nameTextStyle: { color: fg }, splitLine: { lineStyle: { color: line } } },
      yAxis: { axisLabel: { color: fg }, nameTextStyle: { color: fg }, splitLine: { lineStyle: { color: line } } },
    });
  });
}

// Reading Progress Bar, Scrollspy & Back-to-Top
const progEl = document.getElementById("prog");
const bttEl = document.getElementById("btt");
const navLinks = [...document.querySelectorAll('header nav a[href^="#"]')];
const sections = navLinks.map((a) => document.querySelector(a.getAttribute("href"))).filter(Boolean);

window.addEventListener("scroll", () => {
  const h = document.documentElement;
  const max = h.scrollHeight - h.clientHeight;
  if (progEl && max > 0) progEl.style.width = `${(h.scrollTop / max) * 100}%`;
  if (bttEl) bttEl.classList.toggle("show", h.scrollTop > 360);

  let current = "";
  sections.forEach((sec) => {
    if (window.scrollY >= sec.offsetTop - 120) current = `#${sec.id}`;
  });
  navLinks.forEach((a) => a.classList.toggle("on", a.getAttribute("href") === current));
});
bttEl?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

// Image Lightbox
const imgDlg = document.getElementById("img-dlg");
const dlgImg = document.getElementById("dlg-img");
document.querySelectorAll(".gallery-grid img, figure img, figure.paper-fig img").forEach((img) => {
  img.addEventListener("click", () => {
    if (imgDlg && dlgImg) {
      dlgImg.src = img.src;
      imgDlg.showModal();
    }
  });
});

try {
  const savedLang = localStorage.getItem("vca_lang");
  if (savedLang === "en" || savedLang === "vi") setLang(savedLang);
  const savedTheme = localStorage.getItem("vca_theme");
  if (savedTheme === "dark" || savedTheme === "light") htmlEl.setAttribute("data-theme", savedTheme);
  const savedImg = localStorage.getItem("vca_show_img");
  if (savedImg === "0") setImageVisibility(false);
  else setImageVisibility(true);
} catch {}

// Verified Static Data from 02. Trade_project (2015-2024)
const YEARS = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024];
const SHARE_DATA = {
  A: [43.65, 52.06, 43.70, 56.10, 51.51, 45.26, 45.76, 35.41, 31.58, 29.69],
  B: [45.52, 37.04, 45.25, 33.15, 39.10, 45.43, 44.39, 56.04, 58.68, 58.67],
  C: [8.17, 9.12, 10.65, 10.42, 9.15, 8.67, 9.58, 8.32, 9.28, 11.40],
  D: [2.65, 1.78, 0.40, 0.33, 0.24, 0.64, 0.28, 0.24, 0.46, 0.24],
};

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

const COUNTRY_COORDS = {
  VNM: [14.0583, 108.2772, "Target: China+1 hub, EVFTA/CPTPP/RCEP, PDP8/JETP transition"],
  THA: [15.8700, 100.9925, "ASEAN Auto & Electronics hub, RCEP"],
  MYS: [4.2105, 101.9758, "ASEAN Semiconductor Packaging & Petrochemicals"],
  IDN: [-0.7893, 113.9213, "Nickel/EV Battery Supply Chain & Resource Downstream"],
  PHL: [12.8797, 121.7740, "ASEAN Electronics & BPO Services"],
  SGP: [1.3521, 103.8198, "ASEAN Financial, Refining & High-Complexity Hub"],
  CHN: [35.8617, 104.1954, "Global Manufacturing Core; US Section 301 Tariffs"],
  KOR: [35.9078, 127.7669, "High-Tech Semiconductors, Batteries & Shipbuilding"],
  JPN: [36.2048, 138.2529, "Precision Machinery, Capital Goods & Robotics"],
  IND: [20.5937, 78.9629, "Emerging China+1 Competitor, Pharma & IT"],
  USA: [37.0902, -95.7129, "Key Export Destination; Reciprocal/Anti-Circumvention Scrutiny"],
  DEU: [51.1657, 10.4515, "EU Industrial Benchmark; CBAM Carbon Border Mechanism"],
  MEX: [23.6345, -102.5528, "USMCA Nearshoring Benchmark"],
};

const VN_CLUSTERS = [
  { name: "KEZ Bắc Bộ (Hà Nội – Hải Phòng – Bắc Ninh – Thái Nguyên)", lat: 21.05, lng: 106.05, color: "#0b5cab",
    desc: "Cụm Điện tử, Bán dẫn & Thiết bị truyền thông (HS 8517, 8525, 8471, 8542). Hạt nhân: Samsung Thái Nguyên/Bắc Ninh, KCN Đình Vũ–Cát Hải." },
  { name: "KEZ Miền Trung (Đà Nẵng – Chu Lai / Quảng Nam – Dung Quất)", lat: 15.65, lng: 108.45, color: "#0f766e",
    desc: "Cụm Cơ khí, Ô tô & Công nghiệp phụ trợ ven biển (HS 8708, 7208/7210). KKT Mở Chu Lai, KKT Dung Quất, cảng Liên Chiểu." },
  { name: "KEZ Nam Bộ (TP.HCM – Bình Dương – Đồng Nai – BR-VT)", lat: 10.85, lng: 106.85, color: "#c0504d",
    desc: "Cụm Giày dép, Đồ gỗ, Nhựa, Thiết bị điện & Logistics cảng sâu (HS 6404, 9403, 3926, 8544). Cụm cảng Cái Mép – Thị Vải." },
  { name: "KEZ ĐBSCL (Cần Thơ – An Giang – Đồng Tháp – Cà Mau)", lat: 10.03, lng: 105.55, color: "#a65f00",
    desc: "Cụm Chế biến sâu Thủy sản, Gạo & Năng lượng tái tạo ven biển (HS 03, 1006, 16). Định hướng nâng cấp chuỗi giá trị nông sản." },
];

const VN_REGION_COORDS = {
  "Red River Delta": [20.95, 106.10, "Đồng bằng sông Hồng"],
  "Northern Midlands & Mountains": [21.75, 104.85, "Trung du & Miền núi phía Bắc"],
  "North Central & Central Coast": [16.45, 107.60, "Bắc Trung Bộ & Duyên hải miền Trung"],
  "Central Highlands": [12.90, 108.15, "Tây Nguyên"],
  "Southeast": [10.95, 106.85, "Đông Nam Bộ"],
  "Mekong River Delta": [9.95, 105.45, "Đồng bằng sông Cửu Long"],
};

const VN_PORTS = [
  { name: "Cảng Lạch Huyện – Hải Phòng", lat: 20.82, lng: 106.89, desc: "Cửa ngõ xuất khẩu điện tử – cơ khí miền Bắc (KEZ Bắc Bộ)" },
  { name: "Cảng Liên Chiểu – Đà Nẵng & Chu Lai", lat: 16.12, lng: 108.15, desc: "Hành lang logistics miền Trung, cơ khí ô tô (KEZ Miền Trung)" },
  { name: "Cụm cảng Cái Mép – Thị Vải (BR-VT)", lat: 10.52, lng: 107.03, desc: "Cảng nước sâu đón tàu mẹ đi Mỹ/EU (KEZ Nam Bộ)" },
  { name: "Cảng Cần Thơ – Trần Đề", lat: 9.75, lng: 106.05, desc: "Trung tâm xuất khẩu thủy sản, lúa gạo & năng lượng ĐBSCL" },
];

const charts = {};
const renderPlaceholder = (id, msg) => {
  const el = document.getElementById(id);
  if (!el) return;
  const ch = echarts.init(el);
  ch.setOption({ title: { text: msg, left: "center", top: "center", textStyle: { color: "#64748b", fontSize: 12, fontWeight: "normal" } } });
  charts[id] = ch;
};

// Nền bản đồ miễn phí, KHÔNG cần API key. (CARTO basemaps đã chuyển sang yêu cầu key:
// tile trả về hình mờ "API KEY REQUIRED" nên không dùng nữa.)
const ESRI = "https://server.arcgisonline.com/ArcGIS/rest/services";
const ESRI_ATTR = "Tiles &copy; Esri &mdash; Esri, HERE, Garmin, OpenStreetMap contributors";

function makeBaseTiles() {
  const esri = (path, opts = {}) =>
    L.tileLayer(`${ESRI}/${path}/MapServer/tile/{z}/{y}/{x}`, { attribution: ESRI_ATTR, maxZoom: 16, ...opts });
  return {
    "Esri Xám nhạt + nhãn": L.layerGroup([
      esri("Canvas/World_Light_Gray_Base"),
      esri("Canvas/World_Light_Gray_Reference", { maxZoom: 16 }),
    ]),
    "Esri Xám tối + nhãn": L.layerGroup([
      esri("Canvas/World_Dark_Gray_Base"),
      esri("Canvas/World_Dark_Gray_Reference", { maxZoom: 16 }),
    ]),
    "Esri Đường phố": esri("World_Street_Map", { maxZoom: 18 }),
    "Esri Địa hình": esri("World_Topo_Map", { maxZoom: 18 }),
    "Esri Ảnh vệ tinh": esri("World_Imagery", { maxZoom: 18 }),
    "OpenTopoMap": L.tileLayer("https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png", {
      attribution: "&copy; OpenStreetMap contributors, SRTM | &copy; OpenTopoMap (CC-BY-SA)", maxZoom: 17,
    }),
  };
}
const DEFAULT_BASE = "Esri Xám nhạt + nhãn";

function initGISMaps(intlLatest, wbLatest, vesLatest) {
  if (typeof L === "undefined") return;

  // --- 1. BẢN ĐỒ GIS TOÀN CẦU ---
  const baseGlobal = makeBaseTiles();
  const layerTrade = L.layerGroup();
  const layerWDI = L.layerGroup();
  const layerCorridors = L.layerGroup();

  const blocColor = { Target: "#dc2626", ASEAN: "#0284c7", Asia: "#0f766e", Global: "#475569" };
  Object.entries(COUNTRY_COORDS).forEach(([iso3, [lat, lng, note]]) => {
    const rec = (intlLatest || []).find((d) => d.iso3 === iso3);
    const expBn = rec ? (rec.total_export_usd / 1e9).toFixed(1) : "N/A";
    const rcaN = rec ? rec.n_rca_ge_1 : "N/A";
    const pci = rec ? (rec.weighted_pci_rca ?? rec.mean_pci_rca ?? 0).toFixed(3) : "N/A";
    const group = rec ? rec.regionGroup : (iso3 === "VNM" ? "Target" : "Global");
    const radius = rec ? Math.max(7, Math.min(22, Math.sqrt(rec.total_export_usd / 1e9) * 0.45)) : 8;

    L.circleMarker([lat, lng], {
      radius,
      color: blocColor[group] || "#475569",
      fillColor: blocColor[group] || "#475569",
      fillOpacity: 0.72,
      weight: 2,
    })
      .bindPopup(`<strong>${rec ? rec.countryName : iso3} (${iso3})</strong><br/>Xuất khẩu: $${expBn} tỷ<br/>Sản phẩm RCA ≥ 1: ${rcaN} | PCI: ${pci}<br/><em>${note}</em>`)
      .addTo(layerTrade);

    const wRec = (wbLatest || []).find((w) => w.iso3 === iso3);
    if (wRec && wRec.renew_energy_pct != null) {
      L.circleMarker([lat, lng], {
        radius: Math.max(6, Math.min(20, wRec.renew_energy_pct * 0.45)),
        color: "#15803d",
        fillColor: "#22c55e",
        fillOpacity: 0.45,
        weight: 2,
        dashArray: "3,3",
      })
        .bindPopup(`<strong>${iso3} — Năng lượng & Hạ tầng (WDI ${wRec.year})</strong><br/>Năng lượng tái tạo: ${wRec.renew_energy_pct.toFixed(1)}%${wRec.lpi_score != null ? `<br/>LPI Logistics: ${wRec.lpi_score.toFixed(2)}` : ""}`)
        .addTo(layerWDI);
    }
  });

  // Hành lang rủi ro thuế quan (US Anti-circumvention) & EU CBAM
  L.polyline([[14.06, 108.28], [37.09, -95.71]], { color: "#dc2626", weight: 2, dashArray: "6,6", opacity: 0.8 })
    .bindPopup("<strong>Hành lang XK sang Hoa Kỳ</strong><br/>Rủi ro rà soát xuất xứ (ROO) & thuế đối ứng đối với nhóm điện tử lắp ráp (Nhóm B).")
    .addTo(layerCorridors);
  L.polyline([[14.06, 108.28], [51.17, 10.45]], { color: "#d97706", weight: 2, dashArray: "6,6", opacity: 0.85 })
    .bindPopup("<strong>Hành lang XK sang EU (EVFTA / CBAM)</strong><br/>Cơ chế điều chỉnh biên giới Carbon tác động lên Thép (HS 7208/7210) & Nhôm (HS 7616).")
    .addTo(layerCorridors);
  L.polyline([[14.06, 108.28], [35.91, 127.77]], { color: "#0f766e", weight: 1.8, dashArray: "4,4", opacity: 0.75 })
    .bindPopup("<strong>Chuỗi cung ứng Đông Á (Hàn Quốc / Nhật Bản / Trung Quốc)</strong><br/>Nguồn cung linh kiện trung gian cho cụm điện tử Bắc Bộ & cơ khí Nam Bộ.")
    .addTo(layerCorridors);

  const mapGlobal = L.map("map-global", {
    scrollWheelZoom: false,
    layers: [baseGlobal[DEFAULT_BASE], layerTrade, layerCorridors],
  }).setView([20, 45], 2);

  L.control.layers(baseGlobal, {
    "Xuất khẩu & RCA/PCI": layerTrade,
    "Rủi ro Thuế quan & CBAM": layerCorridors,
    "Năng lượng Tái tạo (WDI)": layerWDI,
  }, { collapsed: true }).addTo(mapGlobal);

  // --- 2. BẢN ĐỒ GIS VIỆT NAM ---
  const baseVN = makeBaseTiles();
  const layerKEZ = L.layerGroup();
  const layerVES = L.layerGroup();
  const layerPorts = L.layerGroup();

  VN_CLUSTERS.forEach((c) => {
    L.circleMarker([c.lat, c.lng], {
      radius: 15,
      color: c.color,
      fillColor: c.color,
      fillOpacity: 0.65,
      weight: 2,
    })
      .bindPopup(`<strong>${c.name}</strong><br/>${c.desc}`)
      .addTo(layerKEZ);
  });

  (vesLatest || []).forEach((v) => {
    const coord = VN_REGION_COORDS[v.region];
    if (!coord) return;
    const fdiPct = v.n_firms ? ((v.n_fdi / v.n_firms) * 100).toFixed(2) : "0";
    L.circleMarker([coord[0], coord[1]], {
      radius: Math.max(8, Math.min(22, Math.sqrt(v.n_firms / 1000) * 0.9)),
      color: "#0284c7",
      fillColor: "#38bdf8",
      fillOpacity: 0.45,
      weight: 2,
      dashArray: "3,3",
    })
      .bindPopup(`<strong>${coord[2]} (${v.year})</strong><br/>Tổng DN VES: ${Number(v.n_firms).toLocaleString("vi-VN")}<br/>DN FDI: ${Number(v.n_fdi).toLocaleString("vi-VN")} (${fdiPct}%)<br/>Lao động: ${Number(v.total_labor).toLocaleString("vi-VN")}`)
      .addTo(layerVES);
  });

  VN_PORTS.forEach((pt) => {
    L.circleMarker([pt.lat, pt.lng], {
      radius: 6,
      color: "#7c3aed",
      fillColor: "#a855f7",
      fillOpacity: 0.9,
      weight: 2,
    })
      .bindPopup(`<strong>⚓ ${pt.name}</strong><br/>${pt.desc}`)
      .addTo(layerPorts);
  });
  L.polyline(VN_PORTS.map((p) => [p.lat, p.lng]), { color: "#7c3aed", weight: 2, dashArray: "5,5", opacity: 0.75 })
    .bindPopup("<strong>Hành lang Logistics & Cảng biển Ven biển Việt Nam</strong>")
    .addTo(layerPorts);

  // Ranh giới thật (GADM 4.1, trước sắp xếp 34 tỉnh) được nạp bất đồng bộ; thiếu file thì
  // bản đồ vẫn chạy với các lớp điểm ở trên.
  const layerProv = L.layerGroup();
  const layerReg6 = L.layerGroup();
  const layerKezPoly = L.layerGroup();

  const mapVN = L.map("map-vietnam", {
    scrollWheelZoom: false,
    layers: [baseVN[DEFAULT_BASE], layerReg6, layerKEZ, layerPorts],
  });
  // Ôm trọn lãnh thổ từ Quảng Ninh đến Cà Mau thay vì tâm/zoom cố định
  mapVN.fitBounds([[8.4, 102.1], [23.4, 109.6]], { padding: [10, 10] });

  const vesByRegion = {};
  (vesLatest || []).forEach((v) => { vesByRegion[v.region] = v; });
  const maxFirms = Math.max(1, ...Object.values(vesByRegion).map((v) => Number(v.n_firms) || 0));
  const KEZ_COLOR = { "Northern KEZ": "#0b5cab", "Central KEZ": "#0f766e", "Southern KEZ": "#c0504d", "Mekong KEZ": "#a65f00" };
  const fmt = (n) => Number(n).toLocaleString("vi-VN");

  fetch("data/geo/vn_regions6.geojson").then((r) => (r.ok ? r.json() : null)).then((gj) => {
    if (!gj) return;
    L.geoJSON(gj, {
      style: (f) => {
        const v = vesByRegion[f.properties.region];
        const share = v ? (Number(v.n_firms) || 0) / maxFirms : 0;
        return { color: "#334155", weight: 1.2, fillColor: "#0284c7", fillOpacity: 0.08 + 0.5 * share };
      },
      onEachFeature: (f, layer) => {
        const v = vesByRegion[f.properties.region];
        const fdiPct = v && v.n_firms ? ((v.n_fdi / v.n_firms) * 100).toFixed(2) : "–";
        layer.bindPopup(
          `<strong>${f.properties.region_vi}</strong><br/>${f.properties.n_provinces} tỉnh/thành` +
          (v ? `<br/>Doanh nghiệp VES ${v.year}: ${fmt(v.n_firms)}<br/>DN FDI: ${fmt(v.n_fdi)} (${fdiPct}%)<br/>Lao động: ${fmt(v.total_labor)}` : "")
        );
        layer.on({
          mouseover: (e) => e.target.setStyle({ weight: 2.5 }),
          mouseout: (e) => e.target.setStyle({ weight: 1.2 }),
        });
      },
    }).addTo(layerReg6);
  }).catch(() => {});

  fetch("data/geo/vn_kez.geojson").then((r) => (r.ok ? r.json() : null)).then((gj) => {
    if (!gj) return;
    L.geoJSON(gj, {
      style: (f) => ({ color: KEZ_COLOR[f.properties.kez] || "#475569", weight: 2.5, fillColor: KEZ_COLOR[f.properties.kez] || "#475569", fillOpacity: 0.18 }),
      onEachFeature: (f, layer) => layer.bindPopup(`<strong>${f.properties.kez_vi}</strong><br/>${f.properties.n_provinces} tỉnh/thành (phân vùng theo 00_regions.R)`),
    }).addTo(layerKezPoly);
  }).catch(() => {});

  fetch("data/geo/vn_provinces.geojson").then((r) => (r.ok ? r.json() : null)).then((gj) => {
    if (!gj) return;
    L.geoJSON(gj, {
      style: () => ({ color: "#64748b", weight: 0.8, fillColor: "#94a3b8", fillOpacity: 0.04 }),
      onEachFeature: (f, layer) => {
        const p = f.properties;
        layer.bindTooltip(p.name, { sticky: true });
        layer.bindPopup(`<strong>${p.name}</strong> (mã GSO ${p.gso})<br/>Vùng KT-XH: ${p.region6_vi}${p.kez_vi ? `<br/>${p.kez_vi}` : ""}`);
      },
    }).addTo(layerProv);
  }).catch(() => {});

  // Hạ tầng & cảng biển thực tế từ OSM Geofabrik (tỷ trọng: đường cao tốc, đường sắt, khu công nghiệp, sân bay).
  // OSM là dữ liệu cộng đồng: chỉ dùng để minh họa phân bổ không gian, không phải thống kê chính thức.
  const osmLayerGroup = L.layerGroup();
  // 4 file GeoJSON: lay tu dong roi them vao group khi co du lieu.
  const OSM_STYLE = {
    motorway: { color: "#d97706", weight: 2.2, opacity: 0.9 },
    rail: { color: "#475569", weight: 1.8, opacity: 0.85 },
    airports: { color: "#9d174d", weight: 0, radius: 5, fillColor: "#9d174d", fillOpacity: 0.95 },
  };
  fetch("data/geo/osm_motorway.geojson").then((r) => (r.ok ? r.json() : null)).then((gj) => {
    if (!gj) return;
    osmLayerGroup.addLayer(L.geoJSON(gj, { style: OSM_STYLE.motorway }));
  }).catch(() => {});
  fetch("data/geo/osm_rail.geojson").then((r) => (r.ok ? r.json() : null)).then((gj) => {
    if (!gj) return;
    osmLayerGroup.addLayer(L.geoJSON(gj, { style: OSM_STYLE.rail }));
  }).catch(() => {});
  fetch("data/geo/osm_industrial.geojson").then((r) => (r.ok ? r.json() : null)).then((gj) => {
    if (!gj) return;
    osmLayerGroup.addLayer(L.geoJSON(gj, {
      style: () => ({ color: "#15803d", weight: 1.4, fillColor: "#16a34a", fillOpacity: 0.55 }),
      onEachFeature: (f, layer) => {
        const p = f.properties;
        layer.bindTooltip(p.name || "Khu công nghiệp", { sticky: true });
        layer.bindPopup(`<strong>${p.name || "Khu công nghiệp"}</strong><br/>Diện tích: ${Number(p.km2 || 0).toFixed(2)} km²<br/>Tỉnh: ${p.province || "–"}<br/>Vùng: ${p.region6 || "–"}`);
      },
    }));
  }).catch(() => {});
  fetch("data/geo/osm_airports.geojson").then((r) => (r.ok ? r.json() : null)).then((gj) => {
    if (!gj) return;
    osmLayerGroup.addLayer(L.geoJSON(gj, {
      pointToLayer: (f, latlng) => L.circleMarker(latlng, OSM_STYLE.airports),
      onEachFeature: (f, layer) => {
        const p = f.properties;
        layer.bindTooltip(`${p.iata ? p.iata + " " : ""}${p.name}`, { sticky: true });
        layer.bindPopup(`<strong>${p.iata ? p.iata + " — " : ""}${p.name}</strong><br/>Tỉnh: ${p.province || "–"}<br/>Vùng: ${p.region6 || "–"}`);
      },
    }));
  }).catch(() => {});
  L.control.layers(baseVN, {
    "6 Vùng KT-XH — tô màu theo số DN (VES)": layerReg6,
    "Ranh giới 63 tỉnh/thành": layerProv,
    "4 Vùng KTTĐ — ranh giới": layerKezPoly,
    "4 Vùng KTTĐ — cụm ngành": layerKEZ,
    "Tâm 6 vùng — quy mô DN & FDI": layerVES,
    "Cảng biển & Hành lang GVC": layerPorts,
    "Cao tốc & đường sắt (OSM)": osmLayerGroup,
  }, { collapsed: true }).addTo(mapVN);
}

function initCharts() {
  if (!document.getElementById("chart-shares")) return;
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

  charts.bubble = echarts.init(document.getElementById("chart-bubble"));
  charts.bubble.setOption({
    tooltip: { formatter: (p) => `${p.data[3]} (${p.data[4]})<br/>COG: ${p.data[0]}<br/>CAGR TG: ${p.data[1]}%<br/>VN XK: $${p.data[2]}M` },
    xAxis: { name: "COG", type: "value", min: 0.2, max: 0.55 },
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
    grid: { left: 155, right: 20, top: 16, bottom: 28 },
    xAxis: { type: "value", min: 0.7, max: 1.0 },
    yAxis: { type: "category", data: [...TOP_CANDIDATES].reverse().map((c) => `${c.hs4} ${c.name}`) },
    series: [{ type: "bar", data: [...TOP_CANDIDATES].reverse().map((c) => c.score), itemStyle: { color: "#0b5cab" } }],
  });

  renderPlaceholder("chart-intl-compare", "Đang tải dữ liệu quốc tế...");
  renderPlaceholder("chart-asean-trend", "Đang tải quỹ đạo ASEAN...");
  renderPlaceholder("chart-wdi", "[Chạy 01b_fetch_wdi_macro.py để nạp WDI/WGI]");
  renderPlaceholder("chart-ml-fi", "[Chạy 04b_ml_upgrading.py để nạp Feature Importance]");
  renderPlaceholder("chart-regions", "[Chạy 02_extract_ves_agg.R để nạp VES 6 vùng]");
  renderPlaceholder("chart-vietfin", "Đang tải dữ liệu Vietfin...");

  fetch("data/atlas_bundle.json")
    .then((r) => (r.ok ? r.json() : null))
    .then((bundle) => {
      const intl = bundle?.sources?.intl_benchmarks || bundle?.sources?.atlas_intl || [];
      const yMax = intl.length ? Math.max(...intl.map((d) => d.year)) : 2024;
      const latest = intl.filter((d) => d.year === yMax);
      const wbRows = bundle?.sources?.wb_macro || [];
      const wbValid = wbRows.filter((d) => d.renew_energy_pct != null);
      const yWbMax = wbValid.length ? Math.max(...wbValid.map((d) => d.year)) : 2021;
      const wbLatest = wbRows.filter((d) => d.year === yWbMax);
      const vesRows = bundle?.sources?.ves_regions || [];
      const yVesMax = vesRows.length ? Math.max(...vesRows.map((d) => d.year)) : 2024;
      const vesLatest = vesRows.filter((d) => d.year === yVesMax);

      initGISMaps(latest, wbLatest, vesLatest);

      if (latest.length) {
        const colors = { Target: "#dc2626", ASEAN: "#0284c7", Asia: "#0f766e", Global: "#64748b" };
        charts["chart-intl-compare"].setOption({
          title: { show: false },
          tooltip: { formatter: (p) => `${p.data[3]} (${p.data[4]})<br/>RCA≥1: ${p.data[0]} | PCI: ${p.data[1]}<br/>XK: $${(p.data[2] / 1e9).toFixed(1)}B` },
          xAxis: { name: "Số sản phẩm RCA ≥ 1", type: "value" },
          yAxis: { name: "PCI TB", type: "value" },
          series: [{
            type: "scatter",
            symbolSize: (d) => Math.max(12, Math.sqrt(d[2] / 1e9) * 1.4),
            data: latest.map((d) => [d.n_rca_ge_1, +(d.weighted_pci_rca ?? d.mean_pci_rca ?? 0).toFixed(3), d.total_export_usd, d.countryName, d.regionGroup]),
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
            lineStyle: { width: name === "Việt Nam" ? 3 : 1.6 },
            data: yrs.map((y) => {
              const row = intl.find((r) => r.countryName === name && r.year === y);
              return row ? +(row.total_export_usd / 1e9).toFixed(1) : null;
            }),
          })),
        }, true);
      }

      const wdi = bundle?.sources?.wb_macro;
      if (wdi && wdi.length) {
        const valid = wdi.filter((d) => d.renew_energy_pct != null && !isNaN(d.renew_energy_pct));
        const yW = valid.length ? Math.max(...valid.map((d) => d.year)) : 2021;
        const wLatest = wdi.filter((d) => d.year === yW && d.renew_energy_pct != null && !isNaN(d.renew_energy_pct));
        charts["chart-wdi"].setOption({
          title: { show: false },
          tooltip: { trigger: "axis" },
          grid: { left: 60, right: 20, top: 24, bottom: 30 },
          xAxis: { type: "category", data: wLatest.map((d) => d.iso3) },
          yAxis: { type: "value", name: "% Năng lượng tái tạo" },
          series: [{ type: "bar", data: wLatest.map((d) => +d.renew_energy_pct.toFixed(1)), itemStyle: { color: "#1f7a4d" } }],
        }, true);
      }

      const ml = bundle?.sources?.ml;
      const edaEl = document.getElementById("eda-panel");
      if (edaEl && ml?.eda_summary?.length) {
        edaEl.innerHTML = `<table class="data-table"><thead><tr><th>Biến</th><th>N</th><th>Mean</th><th>SD</th><th>Median</th><th>IQR (P25–P75)</th><th>Skewness</th></tr></thead>
          <tbody>${ml.eda_summary.map((r) => `<tr><td><strong>${r.feature}</strong></td><td>${r.n_valid}</td><td>${r.mean}</td><td>${r.std}</td><td>${r.median}</td><td>${r.p25} – ${r.p75}</td><td>${r.skewness}</td></tr>`).join("")}</tbody></table>`;
      }

      const scanEl = document.getElementById("cluster-scan-panel");
      if (scanEl && ml?.ml_clustering_comparison?.length) {
        scanEl.innerHTML = `<table class="data-table"><thead><tr><th>Số cụm (k)</th><th>BIC (thấp hơn tốt hơn)</th><th>AIC</th><th>Silhouette</th><th>Calinski-Harabasz</th><th>Davies-Bouldin</th></tr></thead>
          <tbody>${ml.ml_clustering_comparison.map((r) => `<tr><td><strong>${r.k}</strong></td><td>${r.BIC}</td><td>${r.AIC}</td><td>${r.Silhouette}</td><td>${r.Calinski_Harabasz}</td><td>${r.Davies_Bouldin}</td></tr>`).join("")}</tbody></table>`;
      }

      const mlEl = document.getElementById("ml-metrics-panel");
      if (ml && ml.ml_model_metrics && mlEl) {
        mlEl.innerHTML = `<table class="data-table"><thead><tr><th>Model</th><th>N</th><th>Pos Rate</th><th>CV ROC-AUC</th><th>CV PR-AUC</th></tr></thead>
          <tbody>${ml.ml_model_metrics.map((m) => `<tr><td><strong>${m.model}</strong></td><td>${m.n_obs}</td><td>${(m.pos_rate * 100).toFixed(1)}%</td><td><strong>${m.cv_roc_auc}</strong></td><td>${m.cv_pr_auc}</td></tr>`).join("")}</tbody></table>`;
      } else if (mlEl) {
        mlEl.textContent = "[Chưa có kết quả ML — chạy scripts/run_all.ps1 để chạy 04b_ml_upgrading.py]";
      }
      if (ml && ml.ml_feature_importance) {
        const fi = [...ml.ml_feature_importance].reverse();
        charts["chart-ml-fi"].setOption({
          title: { show: false },
          tooltip: { trigger: "axis" },
          grid: { left: 130, right: 20, top: 15, bottom: 25 },
          xAxis: { type: "value" },
          yAxis: { type: "category", data: fi.map((f) => f.feature) },
          series: [{ type: "bar", data: fi.map((f) => f.importance), itemStyle: { color: "#0b5cab" } }],
        }, true);
      }

      if (bundle?.sources?.ves_regions?.length) {
        const rows = bundle.sources.ves_regions;
        const latestYear = Math.max(...rows.map((d) => d.year));
        const vesL = rows.filter((d) => d.year === latestYear);
        charts["chart-regions"].setOption({
          title: { show: false },
          tooltip: { trigger: "axis" },
          legend: { bottom: 0 },
          grid: { left: 150, right: 20, top: 20, bottom: 40 },
          xAxis: { type: "value", name: "Số DN" },
          yAxis: { type: "category", data: vesL.map((d) => d.region) },
          series: [
            { name: "Tổng DN", type: "bar", data: vesL.map((d) => d.n_firms), itemStyle: { color: "#0b5cab" } },
            { name: "DN FDI", type: "bar", data: vesL.map((d) => d.n_fdi), itemStyle: { color: "#0284c7" } },
          ],
        }, true);
      }

      if (bundle?.sources?.vietfin_sectors?.length) {
        const vfRows = bundle.sources.vietfin_sectors;
        const secMap = {};
        let totalListed = 0;
        let matchedListed = 0;
        const sourceMap = {};

        vfRows.forEach((r) => {
          const s = r.sector || "Chưa phân loại ngành";
          const cnt = Number(r.n_listed) || 0;
          secMap[s] = (secMap[s] || 0) + cnt;
          totalListed += cnt;
          if (r.vsic2 && r.vsic2 !== "nan" && !String(r.sector).includes("Chưa phân loại")) {
            matchedListed += cnt;
          }
          const src = r.match_source || "Khác";
          sourceMap[src] = (sourceMap[src] || 0) + cnt;
        });

        // Chỉ hiển thị top 15 ngành lớn nhất để biểu đồ nằm ngang vừa vặn, trực quan
        const entries = Object.entries(secMap).sort((a, b) => a[1] - b[1]);
        const hasUnknown = entries.some(([k]) => String(k).includes("Chưa phân loại"));
        const top15 = entries.slice(-15);
        // Nhóm "Chưa phân loại ngành" chỉ chiếm danh mục của (có thể) nhiều nhất và kéo biểu đồ lệch trục:
        // hiển thị riêng ở bảng tóm tắt, chỉ giữ trong biểu đồ khi nó lọt vào top 15.
        const chartEntries = hasUnknown && top15[0][0] !== undefined && top15.length < entries.length
          ? top15.filter(([k]) => !String(k).includes("Chưa phân loại"))
          : top15;
        charts["chart-vietfin"].setOption({
          title: { show: false },
          tooltip: { trigger: "axis" },
          grid: { left: 10, right: 30, top: 15, bottom: 30, containLabel: true },
          xAxis: { type: "value", name: "Số DN niêm yết" },
          yAxis: { type: "category", data: chartEntries.map((e) => e[0]), axisLabel: { fontSize: 11, width: 200, overflow: "truncate" } },
          series: [{ type: "bar", data: chartEntries.map((e) => e[1]), itemStyle: { color: "#0f766e" } }],
        }, true);

        // Bảng tóm tắt kết quả kiểm tra ghép nối MST & mã ngành chính
        const vfSummaryEl = document.getElementById("vietfin-summary-panel");
        if (vfSummaryEl) {
          const pctMatched = totalListed > 0 ? ((matchedListed / totalListed) * 100).toFixed(1) : "0";
          vfSummaryEl.innerHTML = `
            <div style="margin-bottom:10px;font-size:13.5px;">
              <strong>Quy trình ghép nối MST:</strong> Dùng MST (<code>tax_id</code>) của 1.970 DN niêm yết từ Vietfin Platform ghép nối 1:1 với Điều tra Doanh nghiệp (VES 2018–2024 &amp; 2015–2018) để truy xuất mã ngành chính VSIC-2 &amp; VSIC-5 thực tế.
              Kết quả: <strong>${matchedListed.toLocaleString("vi-VN")} / ${totalListed.toLocaleString("vi-VN")}</strong> DN được xác định ngành chính chính xác (tỷ lệ ghép thành công <strong>${pctMatched}%</strong>).
            </div>
            <table class="data-table">
              <thead><tr><th>Nguồn ghép nối qua MST</th><th>Số DN Niêm yết</th><th>Tỷ trọng (%)</th><th>Ý nghĩa phương pháp</th></tr></thead>
              <tbody>
                <tr><td><strong>VES Panel 2018–2024</strong> (chính khóa)</td><td class="num">${(sourceMap["VES_est_2018_2024"] || 0).toLocaleString("vi-VN")}</td><td class="num">${totalListed ? (((sourceMap["VES_est_2018_2024"] || 0) / totalListed) * 100).toFixed(1) : 0}%</td><td>Truy xuất mã ngành chính <code>vsic5_base</code> và tỉnh <code>prov_base</code> từ điều tra mới nhất</td></tr>
                <tr><td><strong>VES Bổ sung 2015–2018</strong></td><td class="num">${(sourceMap["VES_dn2015_2018"] || 0).toLocaleString("vi-VN")}</td><td class="num">${totalListed ? (((sourceMap["VES_dn2015_2018"] || 0) / totalListed) * 100).toFixed(1) : 0}%</td><td>Khôi phục ngành chính cho các DN niêm yết giai đoạn sớm từ trường <code>nganh_kd</code></td></tr>
                <tr><td><strong>Chưa ghép nối được</strong> (no tax ID / unmatched)</td><td class="num">${((sourceMap["unmatched_in_VES"] || 0) + (sourceMap["no_tax_id"] || 0)).toLocaleString("vi-VN")}</td><td class="num">${totalListed ? ((((sourceMap["unmatched_in_VES"] || 0) + (sourceMap["no_tax_id"] || 0)) / totalListed) * 100).toFixed(1) : 0}%</td><td>DN thiếu MST hoặc MST mới thành lập chưa cập nhật kỳ điều tra</td></tr>
              </tbody>
            </table>
          `;
        }
      }

      const econEl = document.getElementById("econometrics-panel");
      if (econEl) {
        const econ = bundle?.sources?.econometrics;
        if (!econ || (!econ.model_diversification_hs4 && !econ.model_regional_spillover_ves)) {
          econEl.textContent = "[Chưa có kết quả hồi quy — chạy scripts/run_all.ps1 để cập nhật 05_econometrics.R]";
        } else {
          const fmtTable = (title, rows) => !rows || !rows.length ? "" : `
            <h4 style="margin:10px 0 6px;color:var(--acc)">${title} (N = ${rows[0].n_obs ?? "?"})</h4>
            <table class="data-table"><thead><tr><th>Biến</th><th>Hệ số</th><th>SE</th><th>t-stat</th><th>p-value</th></tr></thead>
            <tbody>${rows.map((r) => `<tr><td>${r.term}</td><td>${(+r.Estimate).toFixed(4)}</td><td>${(+r["Std. Error"]).toFixed(4)}</td><td>${(+r["t value"]).toFixed(2)}</td><td>${(+r["Pr(>|t|)"]).toFixed(4)}</td></tr>`).join("")}</tbody></table>`;
          econEl.innerHTML = fmtTable("Mô hình 1: Đa dạng hóa Product Space (HS4 × Year)", econ.model_diversification_hs4)
            + fmtTable("Mô hình 2: Lan tỏa FDI & Kết tụ vùng (VSIC2 × Region × Year)", econ.model_regional_spillover_ves);
        }
      }
    })
    .catch((err) => {
      // Surface the failure instead of leaving panels stuck on "loading" forever.
      console.error("atlas_bundle.json failed to load:", err);
      const msg = `[Không nạp được dữ liệu: ${err && err.message ? err.message : err}]`;
      ["eda-panel", "ml-metrics-panel", "cluster-scan-panel", "econometrics-panel"].forEach((id) => {
        const el = document.getElementById(id);
        if (el) el.textContent = msg;
      });
      initGISMaps([]);
    });
}

function renderTable(filterText = "") {
  const tbody = document.querySelector("#candidates-table tbody");
  if (!tbody) return;
  const q = filterText.trim().toLowerCase();
  const list = q ? TOP_CANDIDATES.filter((c) => c.hs4.includes(q) || c.name.toLowerCase().includes(q)) : TOP_CANDIDATES;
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
setTimeout(applyChartTheme, 200);
