<div align="center">
  <img src="./assets/brand/engineering-field-guide.svg" width="100%" alt="Vaidik Gandhi — Build for real use. Engineering field guide." />
</div>

<div align="center">
  <a href="https://vaidikgandhi.vercel.app">PORTFOLIO</a> &nbsp;·&nbsp;
  <a href="https://vaidiktech.app">VAIDIKTECH</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LINKEDIN</a> &nbsp;·&nbsp;
  <a href="mailto:vaidik.gandhi1@gmail.com">EMAIL</a>
</div>

<p align="center"><sub>PRODUCT ENGINEERING &nbsp; / &nbsp; ANDROID &nbsp; / &nbsp; RELIABLE SYSTEMS &nbsp; / &nbsp; APPLIED AI</sub></p>

---

## A little context

I'm **Vaidik Gandhi**, a Computer Science & Engineering (AI & ML) student at **LNCT, Bhopal**, and an independent developer building products through **[VaidikTech](https://vaidiktech.app)**.

Most of my work starts with a practical question: what is someone trying to get done, and what would make the software dependable enough to become part of their daily routine?

That has taken me from Android applications for small businesses to projects about app recovery, nearby-device computing, and traffic optimisation. I enjoy the full engineering loop: understanding the domain, shaping the data model, building the interface, handling edge cases, and checking what happens when the happy path disappears.

## Selected work

<table>
  <tr>
    <td width="25%" valign="top">
      <strong>03</strong><br/>
      <sub>ANDROID PRODUCTS</sub><br/>
      <small>Girvi · JewelBill · AdvoKosh</small>
    </td>
    <td width="25%" valign="top">
      <strong>02</strong><br/>
      <sub>SYSTEMS PROJECTS</sub><br/>
      <small>ResilTrace · NodeMeld</small>
    </td>
    <td width="25%" valign="top">
      <strong>01</strong><br/>
      <sub>TRAFFIC DIGITAL TWIN</sub><br/>
      <small>Q-Transit Nexus</small>
    </td>
    <td width="25%" valign="top">
      <strong>38</strong><br/>
      <sub>BUILDS DOCUMENTED</sub><br/>
      <small>Personal portfolio archive</small>
    </td>
  </tr>
</table>

## 01 / Products — VaidikTech

Three Android products, each built around a different professional workflow. The screenshots below are from the actual applications.

<table>
  <tr>
    <td align="center" valign="top" width="33%">
      <a href="https://play.google.com/store/apps/details?id=com.girvi.app">
        <img src="./assets/products/girvi-icon.png" width="48" alt="Girvi app icon" />
        <h3>Girvi</h3>
      </a>
      <sub>PLEDGE &amp; GIRVI BUSINESSES</sub><br/>
      <sub>GOOGLE PLAY · 100+ DOWNLOADS</sub><br/><br/>
      <a href="https://play.google.com/store/apps/details?id=com.girvi.app"><img src="./assets/products/girvi-dashboard.png" width="164" alt="Girvi app dashboard" /></a>
      <p align="left">A fully offline pledge ledger for customer and item records, loan lifecycle, simple and compound interest, renewals, top-ups, partial payments, and transaction history.</p>
      <p align="left"><sub>KOTLIN · ROOM · MVVM · ANDROID KEYSTORE</sub></p>
      <p><a href="https://play.google.com/store/apps/details?id=com.girvi.app">View on Google Play ↗</a></p>
    </td>
    <td align="center" valign="top" width="34%">
      <a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">
        <img src="./assets/products/jewelbill-icon.png" width="48" alt="JewelBill app icon" />
        <h3>JewelBill</h3>
      </a>
      <sub>JEWELLERY RETAIL</sub><br/>
      <sub>GOOGLE PLAY · 100+ DOWNLOADS</sub><br/><br/>
      <a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice"><img src="./assets/products/jewelbill-dashboard.png" width="164" alt="JewelBill app dashboard" /></a>
      <p align="left">Jewellery billing and shop operations: GST invoices, estimates, metal-weight calculations, old-gold exchange, customer khata, thermal printing, inventory, HUID, karigar, repairs, and daybook.</p>
      <p align="left"><sub>JAVA 17 · ROOM · MVVM · ESC/POS</sub></p>
      <p><a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">View on Google Play ↗</a></p>
    </td>
    <td align="center" valign="top" width="33%">
      <a href="https://www.vaidiktech.app/apps/advokosh/">
        <img src="./assets/products/advokosh-icon.png" width="48" alt="AdvoKosh app icon" />
        <h3>AdvoKosh</h3>
      </a>
      <sub>INDEPENDENT ADVOCATES</sub><br/>
      <sub>GOOGLE PLAY LISTING</sub><br/><br/>
      <a href="https://www.vaidiktech.app/apps/advokosh/"><img src="./assets/products/advokosh-dashboard.png" width="164" alt="AdvoKosh app dashboard" /></a>
      <p align="left">A legal practice desk for matters, clients, court diary, hearing reminders, fee ledgers, statutory tools, document vault, and optional bring-your-own-key AI drafting.</p>
      <p align="left"><sub>KOTLIN · COMPOSE · ROOM · SQLCIPHER · HILT</sub></p>
      <p><a href="https://www.vaidiktech.app/apps/advokosh/">Product details ↗</a></p>
    </td>
  </tr>
</table>

<sub>Google Play download thresholds for Girvi and JewelBill were checked on 17 December 2026. The displayed 100+ figure is a store threshold, not a count of active users.</sub>

The product lesson I keep coming back to: a jewellery invoice, a pledge ledger, and a legal case diary are not generic CRUD screens. Their domain rules, calculations, terminology, and daily habits are the product.

More at **[vaidiktech.app](https://vaidiktech.app)**.

## 02 / Engineering — systems I like building

### [ResilTrace](https://github.com/Vaidik04/ResilTrace)
**Android reliability testing & recovery verification**

An app displaying “Saved” doesn't prove that the data survived a network drop, process death, or restart. ResilTrace is a local-first framework for defining failure scenarios, injecting faults, checking application state, restoring the device, and collecting reproducible evidence.

- Four fault labs: **offline/network, lifecycle, power, and permissions**.
- YAML scenarios with seeds, steps, waits, and assertions.
- ADB, Maestro or UI Automator, Android instrumentation probes, system logs, and a local backend fixture.
- A LIFO cleanup stack so device mutations have corresponding restoration steps.
- Evidence bundles with timelines, screenshots, redacted logs, JSON results, HTML reports, and replay information.

It has four deliberate outcomes: `PASS`, `FAIL`, `INCONCLUSIVE`, and `UNSUPPORTED`. A test that couldn't verify an invariant should never quietly become a pass.

**Stack:** Python 3.11+ · Pytest · YAML · ADB · Android instrumentation · Kotlin probe SDK.

[Explore ResilTrace →](https://github.com/Vaidik04/ResilTrace)

### [NodeMeld](https://github.com/Vaidik04/NodeMeld)
**Peer-to-peer task execution across nearby Android devices**

Can nearby phones cooperate on useful work without depending on a cloud backend? NodeMeld explores that idea with a coordinator/worker model and document OCR as its starting workload.

- Google Nearby Connections using `P2P_CLUSTER`; optional local Wi-Fi sockets discovered through Android NSD.
- Explicit numeric pairing confirmation before image or task data is shared.
- Leased jobs, retries, Room transactions, and SHA-256 result verification.
- Optional socket transport using ECDH P-256 key agreement and AES-256-GCM payload encryption.
- On-device ML Kit recognition for Latin and Devanagari.
- Battery- and thermal-aware concurrency control, plus a workflow DAG composer and simulation layer.

**Stack:** Kotlin 2.0 · Jetpack Compose · Room · DataStore · Nearby Connections · Android NSD · ML Kit.

[Explore NodeMeld →](https://github.com/Vaidik04/NodeMeld)

<div align="center">
  <img src="./assets/diagrams/engineering-systems.svg" width="100%" alt="Technical flows for NodeMeld, ResilTrace, and Q-Transit Nexus" />
</div>

## 03 / Applied research — Q-Transit Nexus

### [Q-Transit Nexus](https://github.com/Vaidik04/q-transit-nexus)
**Multimodal traffic digital twin & route optimisation**

The central question: what happens to a transport network when an incident occurs and the system responds?

The repository connects a SUMO / TraCI simulation layer, a versioned digital-twin state, traffic prediction, an adaptive discrete quantum-inspired particle-swarm optimiser, route application, signal control, and before/after metrics.

The codebase includes:
- Simulation scenarios for normal flow, accidents, congestion, emergency priority, and recovery.
- Digital-twin state for road edges, vehicles, buses, signals, incidents, and EV state of charge.
- Dynamic route and signal application through TraCI.
- A traffic prediction module with temporal feature engineering, lag and rolling features, and leakage-prevention tests.
- Baseline and optimiser experiments with CSV / JSON result artifacts.

**A reproducible result from the repository:** its LightGBM prediction baseline was evaluated on synthetic traffic data using a chronological 70/15/15 split (59,980 training rows and 12,860 test rows). The held-out metrics are shown below.

<div align="center">
  <img src="./assets/diagrams/q-transit-baseline.svg" width="100%" alt="Q-Transit LightGBM baseline metrics at five, ten, and fifteen minute forecast horizons" />
</div>

This is a model-evaluation result on synthetic data—not a live-city traffic result or evidence of a deployed routing system.

[Explore Q-Transit Nexus →](https://github.com/Vaidik04/q-transit-nexus)

## 04 / Research notebook

### HARP-GPU — History-Aware Runtime Prediction for GPU Workloads

A research direction I'm developing around one question: can recent workload history improve GPU runtime prediction when frequency and operating conditions change?

The work connects workload feature engineering, runtime prediction, dynamic frequency scaling, and energy-aware computing. This is an ongoing research direction, not a published result or completed open-source project.

## 05 / Tools & technical range

<details>
  <summary><strong>Languages, frameworks, and systems</strong></summary>
  <br/>
  <table>
    <tr><td><strong>Languages</strong></td><td>Kotlin, Python, Java, TypeScript, JavaScript, SQL, C, C++</td></tr>
    <tr><td><strong>Android</strong></td><td>Jetpack Compose, Room, Coroutines, StateFlow, WorkManager, Hilt, Gradle</td></tr>
    <tr><td><strong>Web / backend</strong></td><td>React, Next.js, Tailwind CSS, FastAPI, Flask, Django</td></tr>
    <tr><td><strong>AI / vision</strong></td><td>OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow, PyTorch</td></tr>
    <tr><td><strong>Data / security</strong></td><td>SQLite, SQLCipher, Android Keystore, local file storage</td></tr>
    <tr><td><strong>Simulation</strong></td><td>SUMO, TraCI, OpenStreetMap / OSMnx, PSO / QPSO variants</td></tr>
  </table>
  <sub>Different tools have different levels of depth across my projects; the linked repositories show how each is used.</sub>
</details>

## How I approach engineering

**Start with the workflow.** Understand the task before designing the screen.  
**Make constraints visible.** Connectivity, privacy, device performance, and cost are design inputs.  
**Protect state.** Backups, interrupted writes, retries, and process death deserve deliberate handling.  
**Verify beyond the UI.** A success message is not the same thing as a correct persisted result.  
**Keep research honest.** Reproducible experiments matter; synthetic data should be labelled as synthetic.

## Outside the code

- **[VaidikRatnam](https://vaidikratnam.com)** — a digital presence for my family's jewellery and gemstone business, where trust and domain knowledge matter as much as the interface.
- **[Personal portfolio](https://vaidikgandhi.vercel.app)** — a searchable archive of projects, experiments, and case studies, including 38 documented builds.

---

<div align="center">
  <strong>Build carefully. Verify the details. Ship something useful.</strong><br/>
  <sub><a href="https://vaidikgandhi.vercel.app">Portfolio</a> &nbsp;·&nbsp; <a href="https://vaidiktech.app">VaidikTech</a> &nbsp;·&nbsp; <a href="https://github.com/Vaidik04">GitHub</a> &nbsp;·&nbsp; <a href="mailto:vaidik.gandhi1@gmail.com">Email</a></sub>
</div>
