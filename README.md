<div align="center">
  <img src="./assets/brand/hero-banner.png" width="100%" alt="Vaidik Gandhi — Build for reality. Shipped Android Products, Reliability Systems, Applied AI." />
</div>

<div align="center">
  <a href="https://vaidikgandhi.vercel.app">PORTFOLIO</a> &nbsp;·&nbsp;
  <a href="https://vaidiktech.app">VAIDIKTECH</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LINKEDIN</a> &nbsp;·&nbsp;
  <a href="mailto:vaidik.gandhi1@gmail.com">EMAIL</a>
</div>

<p align="center"><sub>PRODUCTS THAT SHIP &nbsp; / &nbsp; SYSTEMS THAT HOLD UP &nbsp; / &nbsp; RESEARCH THAT CAN BE TESTED</sub></p>

---

## The work, at a glance

I'm **Vaidik Gandhi**, a Computer Science & Engineering (AI & ML) student at **LNCT, Bhopal**, and the independent builder behind **[VaidikTech](https://vaidiktech.app)**.

My work sits where **product engineering** meets **systems thinking**. On one side, I ship offline-first Android software for real business workflows—pledge ledgers, jewellery billing workstations, and legal practice desks. On the other, I build tools and research prototypes for failure verification, peer-to-peer execution, developer continuity, physical model diagnostics, and real-time traffic optimisation.

The common thread is simple: understand the entire system—not just the surface.

<table>
  <tr>
    <td width="25%" valign="top">
      <h2>03</h2>
      <sub>ANDROID PRODUCTS</sub><br/>
      Girvi · JewelBill · AdvoKosh
    </td>
    <td width="25%" valign="top">
      <h2>100+</h2>
      <sub>DOWNLOADS EACH</sub><br/>
      Girvi &amp; JewelBill on Play Store
    </td>
    <td width="25%" valign="top">
      <h2>06</h2>
      <sub>SYSTEMS &amp; AI REPOS</sub><br/>
      ResilTrace · NodeMeld · Projectra +3
    </td>
    <td width="25%" valign="top">
      <h2>38</h2>
      <sub>BUILDS DOCUMENTED</sub><br/>
      Personal engineering archive
    </td>
  </tr>
</table>

<p><sub><strong>Core stack:</strong> Kotlin · Python · Java · TypeScript · Jetpack Compose · FastAPI · Next.js · PostgreSQL / pgvector · Room SQLite</sub><br/>
<sub><em>Google Play displays the 100+ download threshold for Girvi and JewelBill; this is not an active-user figure.</em></sub></p>

---

## 01 — Shipped Products · VaidikTech

Three products. Three different professions. One principle: **software should fit the way the work actually happens.**

<table>
  <tr>
    <td align="center" valign="top" width="33%">
      <a href="https://play.google.com/store/apps/details?id=com.girvi.app">
        <img src="./assets/products/girvi-icon.png" width="58" alt="Girvi app icon" />
        <h2>GIRVI</h2>
      </a>
      <sub>THE PLEDGE LEDGER</sub><br/>
      <sub>100+ GOOGLE PLAY DOWNLOADS</sub><br/><br/>
      <a href="https://play.google.com/store/apps/details?id=com.girvi.app"><img src="./assets/products/girvi-dashboard.png" width="188" alt="Girvi Android dashboard" /></a>
      <p align="left">A fully offline ledger for pledge businesses: customer and item records, loan lifecycle, simple and compound interest, renewals, top-ups, partial payments, and transaction history.</p>
      <p align="left"><sub>KOTLIN · ROOM · MVVM · KEYSTORE</sub></p>
      <p><a href="https://play.google.com/store/apps/details?id=com.girvi.app">OPEN ON GOOGLE PLAY ↗</a></p>
    </td>
    <td align="center" valign="top" width="34%">
      <a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">
        <img src="./assets/products/jewelbill-icon.png" width="58" alt="JewelBill app icon" />
        <h2>JEWELBILL</h2>
      </a>
      <sub>THE JEWELLERY WORKSTATION</sub><br/>
      <sub>100+ GOOGLE PLAY DOWNLOADS</sub><br/><br/>
      <a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice"><img src="./assets/products/jewelbill-dashboard.png" width="188" alt="JewelBill Android dashboard" /></a>
      <p align="left">Jewellery billing and shop operations: GST invoices, estimates, metal-weight calculations, old-gold exchange, customer khata, ESC/POS printing, inventory, HUID, karigar, repairs, and daybook.</p>
      <p align="left"><sub>JAVA 17 · ROOM · MVVM · ESC/POS</sub></p>
      <p><a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">OPEN ON GOOGLE PLAY ↗</a></p>
    </td>
    <td align="center" valign="top" width="33%">
      <a href="https://www.vaidiktech.app/apps/advokosh/">
        <img src="./assets/products/advokosh-icon.png" width="58" alt="AdvoKosh app icon" />
        <h2>ADVOKOSH</h2>
      </a>
      <sub>THE ADVOCATE'S CASE DESK</sub><br/>
      <sub>PRODUCT LISTING</sub><br/><br/>
      <a href="https://www.vaidiktech.app/apps/advokosh/"><img src="./assets/products/advokosh-dashboard.png" width="188" alt="AdvoKosh Android dashboard" /></a>
      <p align="left">A legal practice desk for matters, clients, court diary, hearing reminders, fee ledgers, statutory tools, document vault, and optional bring-your-own-key AI drafting.</p>
      <p align="left"><sub>KOTLIN · COMPOSE · ROOM · SQLCIPHER · HILT</sub></p>
      <p><a href="https://www.vaidiktech.app/apps/advokosh/">EXPLORE ADVOKOSH ↗</a></p>
    </td>
  </tr>
</table>

> **What I learned shipping these:** a jewellery invoice, a girvi ledger, and a legal case diary are not interchangeable CRUD screens. Their domain rules, calculations, vocabulary, and daily habits *are* the product.

More at **[vaidiktech.app](https://vaidiktech.app)**.

---

## 02 — Systems, Reliability & Developer Tooling

| System | Problem | Architecture & Verification |
|---|---|---|
| **[RESILTRACE](https://github.com/Vaidik04/ResilTrace)**<br/><sub>Python + Kotlin</sub> | *"Saved" in the UI isn't proof data survived a network drop, process death, or restart.* | Seeded YAML scenarios → 4 fault labs (network, lifecycle, power, permissions) → ADB / Maestro / instrumentation probes → LIFO cleanup.<br/>Outcome model: **`PASS · FAIL · INCONCLUSIVE · UNSUPPORTED`**. |
| **[NODEMELD](https://github.com/Vaidik04/NodeMeld)**<br/><sub>Kotlin 2.0 · Compose</sub> | *Can nearby Android phones cooperate on useful work without a cloud backend?* | Coordinator/worker leases over Nearby Connections (`P2P_CLUSTER`) & NSD sockets, numeric pairing, ECDH P-256 + AES-256-GCM, SHA-256 checks, Room transactions, and on-device ML Kit OCR (Latin + Devanagari). |
| **[PROJECTRA](https://github.com/Vaidik04/Projectra)**<br/><sub>TypeScript · Next.js</sub> | *Stepping away from a multi-repo project shouldn't cost half a day of context recovery.* | Multi-repo `Resume Project` graph, read-only GitHub App (HMAC webhooks, discrete health signals—no vanity scores), VS Code offline outbox (no code/keystroke collection), and `pgvector` + FTS citation-checked memory. |

<div align="center">
  <img src="./assets/diagrams/systems-architecture.svg" width="100%" alt="Implementation-level flows for NodeMeld, ResilTrace, and QRoute" />
</div>

---

## 03 — Applied AI, Diagnostics & Quantitative Systems

### [AXIOMFORGE](https://github.com/Vaidik04/AxiomForge)
**Physical model intelligence · Confounding-Aware Diagnostic Investigation (CADI) · Python + TypeScript**

Investigates *why* a physical simulation disagrees with reference observations—combining structural, parametric, and observational explanations with expected-risk experiment selection. Enforces explicit non-identifiability reporting, open-set rejection of inadequate candidate models, and reproducible regression tests, always separating an **experimentally verified cause** from a **plausible explanation**.

<sub>PYTHON · FASTAPI · CELERY · REACT · TYPESCRIPT · TAILWIND</sub> — [Inspect AxiomForge →](https://github.com/Vaidik04/AxiomForge)

---

### [QROUTE](https://github.com/Vaidik04/QRoute)
**Traffic digital twin · dynamic rerouting orchestrator · Python**

Central orchestration backend and control dashboard built with **FastAPI**, **PostgreSQL / PostGIS + SQLite** dual ORM, **SUMO / TraCI**, and **WebSockets**. Ingests road closures and incidents, evaluates affected vehicles, runs **Adaptive D-QPSO** (plus QPSO, PSO, GA, ACO) VRP re-optimisation, applies updated routes to simulation, and streams GeoJSON changes to an interactive Leaflet + Chart.js dashboard.

**Measurable prediction baseline (`q-transit-nexus`):** LightGBM traffic prediction evaluated on synthetic traffic data using a chronological 70/15/15 split (`59,980` training rows, `12,860` held-out test rows):

<div align="center">
  <img src="./assets/diagrams/q-transit-baseline.svg" width="100%" alt="QRoute LightGBM baseline MAPE and R squared across three forecast horizons" />
</div>

<sub>These are synthetic-data evaluation results—not live-city traffic measurements or evidence of a deployed routing service.</sub>

<sub>PYTHON · FASTAPI · POSTGIS · SUMO · TRACI · WEBSOCKETS · AT-DQPSO · LIGHTGBM</sub> — [Explore QRoute →](https://github.com/Vaidik04/QRoute)

---

### [STOCKTRACKER PRO](https://github.com/Vaidik04/StockTracker-Portfolio-Prediction)
**Indian NSE/BSE portfolio accounting, risk analytics & ML forecasting · Python**

- **Accounting & Risk:** FIFO `BUY`/`SELL`/`DIVIDEND`/`SPLIT`/`BONUS` ledger with XIRR and Indian STCG/LTCG tax estimation, plus Beta, Alpha, Sharpe, Sortino, Calmar, and 95% Historical VaR/CVaR.
- **Backtesting & Forecasting:** 5-strategy backtester with slippage/brokerage modeling, `TimeSeriesSplit` walk-forward CV with quantile `GradientBoostingRegressor` cones (`q10`/`q50`/`q90`), and deterministic offline demo fallback.

<sub>PYTHON · FASTAPI · SQLITE (WAL) · SCIKIT-LEARN · TRADINGVIEW LIGHTWEIGHT CHARTS</sub> — [Inspect StockTracker Pro →](https://github.com/Vaidik04/StockTracker-Portfolio-Prediction)

---

### HARP-GPU · History-Aware Runtime Prediction for GPU Workloads
**Ongoing research direction**

Exploring whether recent workload history improves GPU runtime prediction under dynamic frequency scaling and changing operating conditions—connecting workload feature engineering, runtime prediction, and energy-aware computing. *(Ongoing investigation—not a published result or completed product.)*

---

## 04 — How I Work & Full Toolkit

- **Understand the workflow before designing the screen.** Domain rules and daily habits come first.
- **Treat connectivity, privacy, and device constraints as design inputs.** Offline-first and local-first by default.
- **Protect state:** backups, retries, interrupted writes, and process death are normal cases, not edge cases.
- **Verify beyond the UI:** a success toast is not proof of a persisted, consistent result.
- **Keep experiments honest:** label synthetic data, report uncertainty explicitly, and separate verified causes from plausible explanations.

<details>
  <summary><strong>Full engineering toolkit — languages, frameworks, and infrastructure</strong></summary>
  <br/>

  | Area | Technologies |
  |---|---|
  | **Languages** | Kotlin, Python, Java, TypeScript, JavaScript, SQL, C, C++ |
  | **Android** | Jetpack Compose, Room, Coroutines, StateFlow, WorkManager, Hilt, Gradle |
  | **Web & Backend** | React, Next.js, Tailwind CSS, FastAPI, Flask, Django |
  | **AI & Vision** | OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, LightGBM, TensorFlow, PyTorch |
  | **Data & Security** | PostgreSQL (`pgvector`, PostGIS), SQLite (WAL), SQLCipher, Android Keystore |
  | **Simulation & Ops** | SUMO, TraCI, OpenStreetMap / OSMnx, PSO / QPSO, Docker, Pytest |

  <sub>Depth varies by tool; the repositories above show how each is applied in practice.</sub>
</details>

---

## 05 — Beyond Software

- **[VaidikRatnam](https://vaidikratnam.com)** — digital presence for my family's jewellery and gemstone business, keeping me close to the domain knowledge and trust behind real commerce.
- **[Personal Portfolio](https://vaidikgandhi.vercel.app)** — a searchable archive of 38 documented builds, experiments, and case studies.

---

<div align="center">
  <strong>Build something useful. Understand why it works. Prove that it holds up.</strong><br/>
  <sub><a href="https://vaidikgandhi.vercel.app">PORTFOLIO</a> · <a href="https://vaidiktech.app">VAIDIKTECH</a> · <a href="https://github.com/Vaidik04">GITHUB</a> · <a href="mailto:vaidik.gandhi1@gmail.com">EMAIL</a></sub>
</div>
