#!/usr/bin/env python3
"""
Generate a Google Docs styled PDF for MAZHA AI Water Banking Digital Twin (Executive Overview).
100% grounded in verified empirical data and production metrics from https://mazha-ai.vercel.app/.
"""

import os
import subprocess

OUTPUT_HTML = "/tmp/mazha_digital_twin_doc.html"
OUTPUT_PDF_ARTIFACT = "/home/emersion/.gemini/antigravity/brain/d61ca359-20cf-4560-a5ca-6bf5318c0dd8/MAZHA_AI_Water_Banking_Digital_Twin.pdf"
OUTPUT_PDF_PROJECT = "/home/emersion/mazha/MAZHA_AI_Water_Banking_Digital_Twin.pdf"
OUTPUT_PDF_PUBLIC = "/home/emersion/mazha/public/docs/MAZHA_AI_Water_Banking_Digital_Twin.pdf"

html_content = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>MAZHA AI Water Banking Digital Twin</title>
  <style>
    @page {
      size: A4 portrait;
      margin: 16mm 18mm 16mm 18mm;
      @bottom-right {
        content: counter(page);
        font-family: Arial, sans-serif;
        font-size: 9pt;
        color: #5f6368;
      }
    }
    * { box-sizing: border-box; }
    body {
      font-family: Arial, 'Helvetica Neue', Helvetica, sans-serif;
      font-size: 10.5pt;
      line-height: 1.55;
      color: #202124;
      background: #ffffff;
      margin: 0;
      padding: 0;
    }
    .doc-header-banner {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 8px;
      border-bottom: 1px solid #dadce0;
      margin-bottom: 20px;
    }
    .doc-brand-title {
      font-size: 9.5pt;
      font-weight: bold;
      color: #1a73e8;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    .doc-brand-meta {
      font-size: 8.5pt;
      color: #5f6368;
    }
    h1.doc-title {
      font-size: 22pt;
      font-weight: 700;
      color: #202124;
      line-height: 1.2;
      margin: 0 0 6px 0;
    }
    p.doc-subtitle {
      font-size: 10.5pt;
      color: #5f6368;
      margin: 0 0 18px 0;
    }
    .meta-box {
      background: #f8f9fa;
      border: 1px solid #e0e2e6;
      border-left: 4px solid #1a73e8;
      border-radius: 4px;
      padding: 12px 14px;
      margin-bottom: 20px;
      font-size: 9.2pt;
    }
    .meta-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px 18px;
    }
    .meta-label { font-weight: bold; color: #3c4043; }
    h2.section-heading {
      font-size: 14pt;
      font-weight: 700;
      color: #1a73e8;
      margin: 22px 0 8px 0;
      padding-bottom: 4px;
      border-bottom: 1.5px solid #e8f0fe;
      page-break-after: avoid;
    }
    .quote-box {
      background: #f8f9fa;
      border-left: 4px solid #0284c7;
      padding: 10px 14px;
      margin: 10px 0 14px 0;
      font-style: italic;
      color: #334155;
      border-radius: 0 4px 4px 0;
    }
    table.doc-table {
      width: 100%;
      border-collapse: collapse;
      margin: 12px 0 18px 0;
      font-size: 9.2pt;
    }
    table.doc-table th {
      background: #f1f3f4;
      color: #202124;
      font-weight: bold;
      text-align: left;
      padding: 8px 10px;
      border: 1px solid #dadce0;
    }
    table.doc-table td {
      padding: 7px 10px;
      border: 1px solid #dadce0;
      vertical-align: top;
    }
    table.doc-table tr:nth-child(even) td { background: #fafafa; }
    .callout-green {
      background: #e6f4ea;
      border: 1px solid #ceead6;
      border-left: 4px solid #1e8e3e;
      border-radius: 4px;
      padding: 10px 14px;
      margin: 12px 0;
      font-size: 9.5pt;
    }
    .callout-blue {
      background: #e8f0fe;
      border: 1px solid #d2e3fc;
      border-left: 4px solid #1a73e8;
      border-radius: 4px;
      padding: 10px 14px;
      margin: 12px 0;
      font-size: 9.5pt;
    }
    ul, ol { margin: 6px 0 12px 0; padding-left: 22px; }
    li { margin-bottom: 5px; }
    code {
      font-family: 'Courier New', monospace;
      font-size: 9pt;
      background: #f1f3f4;
      padding: 1px 4px;
      border-radius: 3px;
    }
  </style>
</head>
<body>

  <div class="doc-header-banner">
    <div class="doc-brand-title">💧 MAZHA Climate-Tech Platform &bull; Executive System Overview</div>
    <div class="doc-brand-meta">WRI VWBA 2.0 &bull; Live Production Edition</div>
  </div>

  <h1 class="doc-title">MAZHA AI Water Banking Digital Twin</h1>
  <p class="doc-subtitle">Meenachil River Basin (Pala, Kottayam, Kerala) &bull; 100% Empirical EO &amp; Official GoI NWDP Observations</p>

  <div class="meta-box">
    <div class="meta-grid">
      <div><span class="meta-label">Live Production URL:</span> https://mazha-ai.vercel.app/</div>
      <div><span class="meta-label">Provenance API:</span> /api/data/provenance (45 Verified Raw Files)</div>
      <div><span class="meta-label">Study Area:</span> 25 &times; 30 Grid (750 cells, 9.64&deg;&ndash;9.80&deg; N, 76.60&deg;&ndash;76.82&deg; E)</div>
      <div><span class="meta-label">Verified Standard:</span> WRI / Google VWBA 2.0 (&lt; ₹50/kL Target)</div>
    </div>
  </div>

  <h2 class="section-heading">1. What This AI Does</h2>
  <p>In Kerala&rsquo;s Meenachil River Basin (Pala, Bharananganam, Mutholy, Kozhuvanal, Erattupetta, and Teekoy), communities face an intense seasonal paradox:</p>
  <div class="quote-box">
    &ldquo;In June&ndash;July and October&ndash;November, steep monsoon runoff floods valley roads and drains into Vembanad Lagoon within hours. Just 8 to 10 weeks later in February&ndash;April, shallow open wells run dry and towns depend on water tankers.&rdquo;
  </div>
  <p>Why? Steep Western Ghats foothills and compacted laterite hillslopes shed stormflow rapidly instead of banking it underground. <strong>MAZHA</strong> acts as an interactive, physics-locked hydrogeological Digital Twin that answers three practical questions for town planners, college campuses, and panchayats:</p>
  <ul>
    <li><strong>Where</strong> can excess monsoon rainwater be injected underground safely without triggering hill landslides or shallow waterlogging?</li>
    <li><strong>How many Kilolitres (kL)</strong> of freshwater are physically banked beneath a rooftop or check dam after capping at actual vadose storage capacity?</li>
    <li><strong>How much</strong> does the local water table rise (<code>&Delta;h</code>), and what is the audited 10-year cost per kL under Google&rsquo;s WRI VWBA 2.0 criteria?</li>
  </ul>

  <h2 class="section-heading">2. Traditional Water Management vs. Our Production MAZHA System</h2>
  <table class="doc-table">
    <thead>
      <tr>
        <th style="width: 18%;">Feature</th>
        <th style="width: 34%;">Traditional Rainwater Harvesting</th>
        <th style="width: 48%;">MAZHA AI Digital Twin (Live Production Verified)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Site Selection</strong></td>
        <td>Guesswork &mdash; digging recharge pits on steep ridges or impervious clay where they fail.</td>
        <td><strong>Spatial Block AI Classifier:</strong> Scans all <strong>750 grid cells</strong> (425 High Green, 243 Moderate Amber, 22 Low/Marginal Slate, 59 Steep Red, 1 Waterlogged Cyan) with <strong>92.78% out-of-block accuracy</strong> (Macro F1: <strong>0.8592</strong>).</td>
      </tr>
      <tr>
        <td><strong>Water Level Forecasting</strong></td>
        <td>Rearview &mdash; noticing scarcity only after community wells run dry.</td>
        <td><strong>Chronological DWLR Forecaster:</strong> Trained across <strong>281 real GoI DWLR weeks</strong> (2021&ndash;2026), tested on <strong>90 unseen future weeks</strong> after a 7-week purge embargo with <strong>R&sup2; = 0.8229</strong> and <strong>RMSE = 45.7 cm</strong>.</td>
      </tr>
      <tr>
        <td><strong>Safety Guardrails</strong></td>
        <td>No terrain or waterlogging lockouts.</td>
        <td><strong>Hard Physics Masks:</strong> Blocks artificial recharge where Copernicus DEM slope <strong>&gt; 20.0&deg;</strong> (e.g., Teekoy <code>37.97&deg;</code>) or DTWL <strong>&lt; 2.0 m bgl</strong> (<code>Punjar 1.98 m</code> year-round; 6 cells in Jul&ndash;Sep monsoon).</td>
      </tr>
      <tr>
        <td><strong>Rooftop &amp; Aquifer Planning</strong></td>
        <td>Static generic estimates.</td>
        <td><strong>Google Open Buildings V3 Simulator:</strong> Exact polygon footprints (e.g., St. Thomas College <code>30,535 m&sup2;</code> across 73 buildings, Plus Code <code>6JXRPM7M+G583</code>) capped against real 400 m community cone vadose room (<code>502,655 m&sup2;</code>, <code>S<sub>y</sub> = 0.02</code>).</td>
      </tr>
      <tr>
        <td><strong>Funding &amp; Certification</strong></td>
        <td>Hard to audit for CSR or climate grants.</td>
        <td><strong>WRI VWBA 2.0 Audit Card:</strong> Computes 10-year 6% discounted unit cost &mdash; <strong>₹1.49 &ndash; ₹4.23 / kL</strong> across the 6 feasible anchor campuses and <strong>₹3.03 / kL</strong> across 6 basin structures (well below the <strong>₹50 / kL</strong> ceiling).</td>
      </tr>
      <tr>
        <td><strong>Language Access</strong></td>
        <td>English-only engineering reports.</td>
        <td><strong>100% Bilingual (English / മലയാളം):</strong> Live toggle across HUD metrics, map pins, simulators, and exportable Audit Cards.</td>
      </tr>
    </tbody>
  </table>

  <h2 class="section-heading">3. Verified Real-World Data Sources (Zero Synthetic Policy)</h2>
  <p>Every map cell, building footprint, groundwater curve, and validation score in MAZHA traces to <strong>45 cryptographically hashed raw datasets</strong> exposed via <code>/api/data/provenance</code>. Where earlier documentation referenced login-gated portals or contained misnamed agency labels, those were replaced with verified open government and scientific observations:</p>
  <table class="doc-table">
    <thead>
      <tr>
        <th style="width: 24%;">Layer</th>
        <th style="width: 48%;">Verified Empirical Data Source</th>
        <th style="width: 28%;">Coverage / Key Finding</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Topography &amp; Slope</strong></td>
        <td>Copernicus DEM GLO-30 COG (AWS Open Data, 30m pixel resolution).</td>
        <td><code>648 &times; 864</code> px (0.08&ndash;1,112.84 m); isolates 59 cells &gt; 20.0&deg;.</td>
      </tr>
      <tr>
        <td><strong>Building Roofs</strong></td>
        <td>Google Open Buildings V3 (<code>polygons_s2_level_4_gzip/3b1_buildings.csv.gz</code>).</td>
        <td><code>375,846</code> polygons in Meenachil bbox (<code>117,182</code> inside 750-cell grid = <code>12.32 km&sup2;</code>).</td>
      </tr>
      <tr>
        <td><strong>Land Cover &amp; Soils</strong></td>
        <td>ESA WorldCover 10m v200 (Sentinel-2) + ISRIC SoilGrids 250m (Saxton-Rawls) + KSGWD dug-well depths <em>(replaces GEE Dynamic World &amp; misnamed TGWD)</em>.</td>
        <td><code>1920 &times; 2640</code> 10m pixels; <i>K</i><sub>sat</sub> <code>2.38&ndash;7.68 mm/h</code> (<code>2.81&ndash;6.54 mm/h</code> cell avg); saprolite <code>5.69&ndash;11.52 m</code>.</td>
      </tr>
      <tr>
        <td><strong>Rainfall &amp; Weather</strong></td>
        <td>Kerala SW Daily Rain Gauges (<code>ERATTUPETTA-RH</code>, <code>F.C.S. Kanjirapally</code>, <code>Kozha</code>, <code>Pampadi Veloor</code>, <code>Kottayam</code>) + ECMWF ERA5-Land + NASA POWER + Open-Meteo <em>(replaces Earthdata GPM HDF5)</em>.</td>
        <td><code>2,642&ndash;3,843 mm/yr</code> SW/NE monsoon gradient; 2001&ndash;2026 daily weather &amp; soil moisture (<code>38.5% / 34.8% / 42.6%</code>).</td>
      </tr>
      <tr>
        <td><strong>Water Table &amp; River Telemetry</strong></td>
        <td>GoI NWDP KSGWD + CGWB (87 deduplicated Kriging wells, 281 weekly DWLRs 2021&ndash;2026, 300 monthly wells 2001&ndash;2026) + HydroSHEDS v10 (230 reaches) + CWC gauges.</td>
        <td><strong>20 mapped stations:</strong> 10 Nov 2026 6-hr DWLRs, 2 CWC river gauges (<code>KIDANGOOR</code> &amp; <code>KALATHUKADAVU</code>), 6 inside-grid KSGWD monthly wells, <code>PALA</code> (2021&ndash;22), <code>ERATTUPETTA-RH</code>.</td>
      </tr>
    </tbody>
  </table>

  <h2 class="section-heading">4. How Our Telemetry Covers the 25 &times; 30 Focus Map</h2>
  <p>In the actual Government of India NWDP network, automated <strong>6-hourly DWLR</strong> sensors ring the Meenachil basin (<code>Kidangoor_1</code>, <code>Pampady_1</code>, <code>Kuravilangad_1</code>, <code>Poonjar_1</code>, <code>Ettumannur_1</code>, <code>Karimkunnam2_1</code>, <code>Kudiyathoor</code>, <code>BW 120</code>, <code>KL047 Vijayapuram</code>, <code>KL062 Velliyamattom</code>), while central Pala, Mutholy, Cherpunkal, and Bharananganam have no permanent automated DWLR piezometer. To ensure full valley visibility without inventing sensor values, MAZHA plots:</p>
  <ul>
    <li><strong>10 Automated 6-Hourly DWLR Piezometers (Purple 📡):</strong> Updated through <code>2026-11-30</code> (<code>1.18 m</code> at <code>Karimkunnam2_1</code> correctly flagged <code>MASKED &lt; 2m</code>; others <code>2.77&ndash;6.44 m</code>).</li>
    <li><strong>2 Active 2026 CWC River Telemetry Stations (Blue 🌊):</strong> <code>KIDANGOOR</code> (<code>14.38 m&sup3;/s</code>, <code>2026-11-26</code>) and <code>KALATHUKADAVU</code> (<code>2.60 m&sup3;/s</code>, <code>2026-10-31</code>).</li>
    <li><strong>6 Active Inside-Grid KSGWD Monthly Wells (Teal 💧):</strong> <code>KLKTMSPZ07</code> (Pala MG HSS: <code>5.48 m</code>), <code>KLKTMPZBW09</code> (Cherpunkal: <code>4.86 m</code>), <code>KLKTMPZBW13</code> (Payyanikulam: <code>2.92 m</code>), <code>KLKTMPZBW21</code> (Ezhacherry: <code>4.74 m</code>), <code>KLKTMOW10</code> (Neeloor: <code>5.85 m</code>), and <code>KLKTMOW19</code> (Poonjar: <code>2.31 m</code>).</li>
    <li><strong>2 Kerala SW Historic / Rain Reference Stations (Slate):</strong> <code>PALA</code> hourly river telemetry (<code>6.50 m</code> last stage, 15,771 rows 2021&ndash;2022) and <code>ERATTUPETTA-RH</code> daily rain gauge (<code>3,843.3 mm/yr</code>).</li>
  </ul>

  <h2 class="section-heading">5. AI Validation &amp; Hydrogeological Forecasts (Zero Leakage)</h2>
  <div class="callout-blue">
    <ul>
      <li><strong>Spatial Classifier (SE Quadrant Held Out):</strong> Trained on 570 cells (NW/NE/SW) and tested on 180 completely unseen SE Quadrant cells &rarr; <strong>92.78% Accuracy</strong> (Macro F1: <strong>0.8592</strong>). Top real predictors: Rubber/Plantation LULC (31.56%), Copernicus Slope (19.65%), Highland Forest (16.04%).</li>
      <li><strong>Temporal DWLR Forecaster (7-Week Purge Embargo):</strong> Trained on 176 weeks (<code>2021-05-02 &rarr; 2024-12-15</code>), purged 7 overlapping lag weeks, tested on 90 unseen future weeks (<code>2025-02-09 &rarr; 2026-11-22</code>) &rarr; <strong>R&sup2; = 0.8229</strong>, <strong>RMSE = 45.7 cm</strong>, <strong>MAE = 32.3 cm</strong>. Secondary 25-year monthly KSGWD benchmark (81 test months): <strong>R&sup2; = 0.6380</strong>, <strong>RMSE = 47.9 cm</strong>.</li>
    </ul>
  </div>

  <h2 class="section-heading">6. Real Anchor Rooftops &amp; Three Safety Guardrails</h2>
  <ul>
    <li><strong>St. Thomas College &amp; Cathedral Campus, Pala (Default Site):</strong> <code>30,535.3 m&sup2;</code> across 73 Open Buildings V3 roofs (3.38&deg; slope, 3,281.2 mm rain) &rarr; harvests <code>69,829&ndash;69,834 kL</code>, delivering <strong>24,744&ndash;24,765 kL/yr Net VWBA Credit</strong> (<code>+246 cm</code> water table rise) at <strong>₹4.23 / kL</strong>.</li>
    <li><strong>Other 5 Feasible Anchor Sites:</strong> Pala Municipal (₹1.79/kL), Bharananganam (₹1.83/kL), Mutholy (₹1.88/kL), Kozhuvanal (₹2.00/kL), and Erattupetta Market (₹1.49/kL).</li>
    <li><strong>Guardrail 1 &mdash; Landslide Mask (&gt; 20.0&deg;):</strong> Teekoy Upper Hill Slopes (<code>37.97&deg;</code>) and 59 steep grid cells are blocked (<code>0.0 kL</code> injection).</li>
    <li><strong>Guardrail 2 &mdash; Waterlogging Mask (&lt; 2.0 m bgl):</strong> Blocks <code>Punjar</code> (<code>1.98 m</code> year-round) and caps injection at available vadose deficit <code>(DTWL<sub>pre</sub> - 2.0) &times; S<sub>y</sub> &times; A<sub>zone</sub></code>.</li>
    <li><strong>Guardrail 3 &mdash; ₹50 / kL ESG Ceiling:</strong> Default ₹15.0 L optimizer selects 6 optimal sites (₹14.85 L spent) adding <strong>+49,086.7 kL/yr</strong> at <strong>₹3.03 / kL</strong>.</li>
  </ul>

  <h2 class="section-heading">7. Quick Reference FAQ</h2>
  <table class="doc-table">
    <thead>
      <tr>
        <th style="width: 30%;">Question</th>
        <th style="width: 70%;">Verified Answer</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Where is MAZHA hosted live?</strong></td>
        <td><code>https://mazha-ai.vercel.app/</code> (full Bilingual UI, PDF docs at <code>/docs/</code>, SHA-256 audit at <code>/api/data/provenance</code>).</td>
      </tr>
      <tr>
        <td><strong>Is any synthetic data left?</strong></td>
        <td><strong>Zero.</strong> Every cell, roof polygon, weekly/monthly well curve, stream gauge, and ML score comes from the 45 raw verified files.</td>
      </tr>
      <tr>
        <td><strong>Why are some grid tiles gray?</strong></td>
        <td>They represent 22 real steep forested foothill cells (17.4&deg;&ndash;20.0&deg; slope, <code>RSI 44.5&ndash;47.9 &lt; 48</code>) rendered in Slate (<code>#64748b</code>) as Low/Marginal suitability.</td>
      </tr>
      <tr>
        <td><strong>How accurate are the AI models?</strong></td>
        <td><code>92.78%</code> out-of-block Spatial Suitability (<code>Macro F1 = 0.8592</code>) and <code>R&sup2; = 0.8229</code> (<code>RMSE = 45.7 cm</code>) on 90 unseen future DWLR weeks.</td>
      </tr>
      <tr>
        <td><strong>What equations power the physics?</strong></td>
        <td>Catchment Yield (<code>P&times;A&times;C<sub>r</sub>&times;0.82</code>), AHP 7-Layer <code>RSI</code>, USDA SCS-CN + AMC, FAO-56 Penman-Monteith <code>ET<sub>0</sub></code>, Water Table Fluctuation (<code>WTF</code>), 52-week <code>dS<sub>g</sub>/dt</code> + MRC Baseflow, and WRI <code>VWBA 2.0</code>.</td>
      </tr>
    </tbody>
  </table>

  <div class="callout-green">
    <strong>Verified Production Alignment:</strong> Every metric in this overview matches the Mathematical Calculations Manual (<code>MAZHA_Mathematical_Calculations_Manual.pdf</code>) and live Vercel runtime outputs verified on commit <code>a318fd2</code>.
  </div>

</body>
</html>
"""

with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
    f.write(html_content)

cmd = [
    "google-chrome",
    "--headless",
    "--no-sandbox",
    "--disable-gpu",
    "--no-pdf-header-footer",
    "--virtual-time-budget=4000",
    "--run-all-compositor-stages-before-draw",
    f"--print-to-pdf={OUTPUT_PDF_ARTIFACT}",
    OUTPUT_HTML,
]
res = subprocess.run(cmd, capture_output=True, text=True)
print(f"Chrome exited with {res.returncode}")
if os.path.exists(OUTPUT_PDF_ARTIFACT):
    subprocess.run(["cp", OUTPUT_PDF_ARTIFACT, OUTPUT_PDF_PROJECT], check=True)
    subprocess.run(["cp", OUTPUT_PDF_ARTIFACT, OUTPUT_PDF_PUBLIC], check=True)
    info = subprocess.run(["pdfinfo", OUTPUT_PDF_ARTIFACT], capture_output=True, text=True)
    print(info.stdout)
else:
    raise RuntimeError(f"Failed to generate PDF: {res.stderr}")
