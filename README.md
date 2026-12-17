<div align="center">
  <img src="./assets/brand/systems-studio.svg" width="100%" alt="Vaidik Gandhi — Build for reality. Systems studio." />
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

I'm **Vaidik Gandhi**, a Computer Science & Engineering (AI & ML) student at **LNCT, Bhopal**, and an independent product builder at **[VaidikTech](https://vaidiktech.app)**.

My work sits where product engineering meets systems thinking. I build Android software for real business workflows, and I explore harder engineering questions around offline reliability, peer-to-peer execution, traffic optimisation, and GPU performance.

The common thread is that I want to understand the entire system—not just make the interface look finished.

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
      Girvi and JewelBill store listings
    </td>
    <td width="25%" valign="top">
      <h2>02</h2>
      <sub>SYSTEMS PROJECTS</sub><br/>
      NodeMeld · ResilTrace
    </td>
    <td width="25%" valign="top">
      <h2>38</h2>
      <sub>BUILDS DOCUMENTED</sub><br/>
      Personal engineering archive
    </td>
  </tr>
</table>

<sub>Google Play displays the 100+ download threshold for Girvi and JewelBill; this is not an active-user figure. Checked 17 December 2026.</sub>

## 01 — Products / VaidikTech

Three products. Three different professions. One principle: software should fit the way the work actually happens.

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

**What I learned building these:** a jewellery invoice, a girvi ledger, and a legal case diary are not interchangeable CRUD screens. Their domain rules, calculations, vocabulary, and daily habits are the product.

More: **[vaidiktech.app](https://vaidiktech.app)**.

## 02 — Systems / engineering work

These are the two projects that best represent the kind of engineering problems I like to work on.

### [RESILTRACE](https://github.com/Vaidik04/ResilTrace)  
**Android reliability testing · Python + Kotlin**

> An app showing “Saved” is not proof that the data survived a network drop, process death, or restart.

ResilTrace turns failure testing into a reproducible workflow:

```text
SCENARIO YAML → FAULT LAB → DEVICE / APP → STATE PROBES → INVARIANTS → EVIDENCE
```

- Four fault labs: network, lifecycle, power, and permissions.
- Seeded YAML scenarios with actions, waits, and assertions.
- ADB, Maestro / UI Automator, Android instrumentation probes, system logs, and a local backend fixture.
- LIFO cleanup so device changes have matching restoration steps.
- Reports with timelines, screenshots, redacted logs, JSON results, HTML output, and replay commands.

Its result model is deliberately honest: **PASS · FAIL · INCONCLUSIVE · UNSUPPORTED**. A test that could not verify an invariant does not become a pass.

<sub>PYTHON 3.11+ · PYTEST · ADB · YAML · ANDROID INSTRUMENTATION · KOTLIN PROBE SDK</sub>

[Inspect the implementation →](https://github.com/Vaidik04/ResilTrace)

### [NODEMELD](https://github.com/Vaidik04/NodeMeld)  
**Peer-to-peer Android computing · Kotlin**

> Can nearby Android phones cooperate on useful work without relying on a cloud backend?

NodeMeld uses a coordinator / worker model to distribute image-processing and OCR tasks among nearby devices.

- Google Nearby Connections with `P2P_CLUSTER`; optional local Wi-Fi sockets discovered through Android NSD.
- Numeric pairing confirmation before task or image data is shared.
- Leased jobs, retries, Room transactions, and SHA-256 result verification.
- Optional socket transport with ECDH P-256 key agreement and AES-256-GCM payload encryption.
- On-device ML Kit recognition for Latin and Devanagari.
- Battery- and thermal-aware concurrency control, workflow DAGs, and simulation tooling.

<sub>KOTLIN 2.0 · JETPACK COMPOSE · ROOM · DATASTORE · NEARBY CONNECTIONS · ML KIT</sub>

[Inspect the implementation →](https://github.com/Vaidik04/NodeMeld)

<div align="center">
  <img src="./assets/diagrams/systems-architecture.svg" width="100%" alt="Implementation-level flows for NodeMeld, ResilTrace, and Q-Transit" />
</div>

## 03 — Applied AI / Q-Transit Nexus

### [Q-TRANSIT NEXUS](https://github.com/Vaidik04/q-transit-nexus)  
**Multimodal traffic digital twin · simulation · optimisation**

The question: what happens to a transport network when conditions change and an optimiser reacts?

The repository connects SUMO / TraCI simulation, a versioned digital-twin state, traffic prediction, adaptive discrete quantum-inspired particle-swarm optimisation, dynamic route application, signal control, and before/after metrics.

The system contains scenario runners for normal flow, accidents, congestion, emergency priority, and recovery. Its prediction module includes temporal feature engineering, lag and rolling features, and explicit leakage-prevention tests.

**A measurable result from the repository:** the current LightGBM traffic-prediction baseline was evaluated on synthetic traffic data using a chronological 70/15/15 split: 59,980 training rows and 12,860 held-out test rows.

<div align="center">
  <img src="./assets/diagrams/q-transit-baseline.svg" width="100%" alt="Q-Transit LightGBM baseline MAPE and R squared across three forecast horizons" />
</div>

These are synthetic-data model-evaluation results—not live-city traffic measurements or evidence of a deployed routing service.

<sub>PYTHON · LIGHTGBM / GNN WORK · SUMO · TRACI · FASTAPI · AT-DQPSO</sub>

[Explore Q-Transit Nexus →](https://github.com/Vaidik04/q-transit-nexus)

## 04 — Research / HARP-GPU

### HARP-GPU · History-Aware Runtime Prediction for GPU Workloads

Can recent workload history improve GPU runtime prediction when frequency and operating conditions change?

This research direction connects workload feature engineering, runtime prediction, dynamic frequency scaling, and energy-aware computing. It is ongoing investigation—not a published result or a completed product.

## 05 — Engineering toolkit

<details>
  <summary><strong>Languages, frameworks, and tools I work with</strong></summary>
  <br/>
  | Area | Technologies |
  |---|---|
  | Languages | Kotlin, Python, Java, TypeScript, JavaScript, SQL, C, C++ |
  | Android | Jetpack Compose, Room, Coroutines, StateFlow, WorkManager, Hilt, Gradle |
  | Web / backend | React, Next.js, Tailwind CSS, FastAPI, Flask, Django |
  | AI / vision | OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow, PyTorch |
  | Data / security | SQLite, SQLCipher, Android Keystore, local storage |
  | Simulation | SUMO, TraCI, OpenStreetMap / OSMnx, PSO / QPSO |
  <sub>Different tools have different levels of depth; the project repositories show how each is used.</sub>
</details>

## How I work

- **Understand the workflow before designing the screen.**
- **Treat connectivity, privacy, and device constraints as design inputs.**
- **Protect state:** backups, retries, interrupted writes, and process death are normal cases.
- **Verify beyond the UI:** a success message is not proof of a correct persisted result.
- **Keep experiments honest:** reproducibility matters, and synthetic data must be labelled.

## Beyond software

**[VaidikRatnam](https://vaidikratnam.com)** — a digital presence for my family's jewellery and gemstone business. It keeps me close to the domain knowledge and trust behind a real business.

**[Personal portfolio](https://vaidikgandhi.vercel.app)** — a searchable archive of 38 documented builds, experiments, and case studies.

---

<div align="center">
  <strong>Build something useful. Understand why it works. Prove that it holds up.</strong><br/>
  <sub><a href="https://vaidikgandhi.vercel.app">PORTFOLIO</a> · <a href="https://vaidiktech.app">VAIDIKTECH</a> · <a href="https://github.com/Vaidik04">GITHUB</a> · <a href="mailto:vaidik.gandhi1@gmail.com">EMAIL</a></sub>
</div>
