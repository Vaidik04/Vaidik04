<div align="left">
  <p><sub>VAIDIK GANDHI &nbsp; / &nbsp; INDEPENDENT DEVELOPER · BHOPAL, INDIA</sub></p>
  <h1>Building products. Engineering systems. Showing the work.</h1>
  <p><strong>Android developer and independent product builder working across offline-first apps, reliability engineering, peer-to-peer systems, and applied AI.</strong></p>
  <p>
    <a href="https://vaidikgandhi.vercel.app">Portfolio</a> &nbsp;·&nbsp;
    <a href="https://vaidiktech.app">VaidikTech</a> &nbsp;·&nbsp;
    <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LinkedIn</a> &nbsp;·&nbsp;
    <a href="mailto:vaidik.gandhi1@gmail.com">Email</a>
  </p>
</div>

---

## The short version

I'm a B.Tech student in **Computer Science & Engineering (AI & ML) at LNCT, Bhopal**, and I build software through **VaidikTech**, my independent product studio.

I like taking a problem all the way from a person's daily workflow to a working application: understanding the domain, designing the data model, making the interface, handling edge cases, and seeing what happens when the app is used outside a perfect demo.

That has led me down two connected paths:

- **Products people can use:** Android apps for pledge businesses, jewellery retailers, and independent advocates.
- **Systems worth investigating:** tools for Android recovery testing, cooperative computing between nearby phones, and intelligent traffic simulation.

I care about the details underneath a product just as much as the screen: data integrity, local storage, retries, failure recovery, scheduling, and whether a system can explain what it did.

## Proof of work

<table>
  <tr>
    <td width="33%" valign="top">
      <strong>03</strong><br/>
      <sub>ANDROID PRODUCTS PUBLISHED</sub><br/>
      Girvi · JewelBill · AdvoKosh
    </td>
    <td width="33%" valign="top">
      <strong>100+</strong><br/>
      <sub>GOOGLE PLAY DOWNLOADS</sub><br/>
      Girvi and JewelBill each show 100+ on their public listings.
    </td>
    <td width="34%" valign="top">
      <strong>Systems + research</strong><br/>
      <sub>PUBLIC ENGINEERING REPOSITORIES</sub><br/>
      NodeMeld · ResilTrace · Q-Transit Nexus
    </td>
  </tr>
</table>

<sub>Download figures are the public Google Play listing thresholds, not active-user counts. Last checked: 17 December 2026.</sub>

## Products I've shipped

I build for professions that are often forced to adapt generic software to specialised work. These products are deliberately different because the people using them have different records, calculations, and routines.

<table>
  <tr>
    <td align="center" valign="top" width="33%">
      <a href="https://play.google.com/store/apps/details?id=com.girvi.app">
        <img src="./assets/products/girvi-icon.png" width="54" alt="Girvi app icon" />
        <h3>Girvi</h3>
      </a>
      <sub>FOR PLEDGE &amp; GIRVI BUSINESSES</sub>
      <p><a href="https://play.google.com/store/apps/details?id=com.girvi.app"><img src="https://img.shields.io/badge/Google_Play-100%2B_downloads-2f6f55?style=flat-square&logo=googleplay&logoColor=white" alt="Google Play 100+ downloads" /></a></p>
      <a href="https://play.google.com/store/apps/details?id=com.girvi.app"><img src="./assets/products/girvi-dashboard.png" width="156" alt="Girvi Android dashboard screenshot" /></a>
      <p align="left">An offline-first pledge ledger for customer and item records, loan lifecycle, simple and compound interest, renewals, top-ups, partial payments, and transaction history.</p>
      <p align="left"><sub>KOTLIN · ROOM · MVVM · ANDROID KEYSTORE</sub></p>
    </td>
    <td align="center" valign="top" width="34%">
      <a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">
        <img src="./assets/products/jewelbill-icon.png" width="54" alt="JewelBill app icon" />
        <h3>JewelBill</h3>
      </a>
      <sub>FOR JEWELLERY RETAILERS</sub>
      <p><a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice"><img src="https://img.shields.io/badge/Google_Play-100%2B_downloads-2f6f55?style=flat-square&logo=googleplay&logoColor=white" alt="Google Play 100+ downloads" /></a></p>
      <a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice"><img src="./assets/products/jewelbill-dashboard.png" width="156" alt="JewelBill Android dashboard screenshot" /></a>
      <p align="left">Jewellery billing and shop operations: GST invoices, estimates, metal-weight calculations, old-gold exchange, customer khata, ESC/POS printing, inventory, HUID, karigar, repairs, and daybook.</p>
      <p align="left"><sub>JAVA 17 · ROOM · MVVM · ESC/POS</sub></p>
    </td>
    <td align="center" valign="top" width="33%">
      <a href="https://play.google.com/store/apps/details?id=com.vakalat.app">
        <img src="./assets/products/advokosh-icon.png" width="54" alt="AdvoKosh app icon" />
        <h3>AdvoKosh</h3>
      </a>
      <sub>FOR INDEPENDENT ADVOCATES</sub>
      <p><a href="https://play.google.com/store/apps/details?id=com.vakalat.app">Google Play ↗</a></p>
      <a href="https://www.vaidiktech.app/apps/advokosh/"><img src="./assets/products/advokosh-dashboard.png" width="156" alt="AdvoKosh Android dashboard screenshot" /></a>
      <p align="left">A legal practice desk for matters, clients, court diary, hearing reminders, fee ledgers, statutory tools, document vault, and optional BYOK AI drafting.</p>
      <p align="left"><sub>KOTLIN · COMPOSE · ROOM · SQLCIPHER · HILT</sub></p>
    </td>
  </tr>
</table>

**The product lesson:** a jewellery invoice, a girvi ledger, and a legal case diary are not just three database forms. The domain rules are the product. The software has to fit the way each person already works.

More about the products: **[VaidikTech](https://vaidiktech.app)**.

## Engineering projects

These are the repositories I would open first if you want to understand the engineering problems I enjoy.

### [NodeMeld](https://github.com/Vaidik04/NodeMeld) — nearby phones, shared work

**Question:** can a group of Android devices cooperate on a useful workload without depending on a cloud backend?

NodeMeld uses a coordinator/worker model to distribute image-processing and OCR tasks between nearby Android phones. OCR is the workload; the interesting engineering is task coordination when phones have limited battery, changing connectivity, and different processing capacity.

What is implemented and documented:

- Google Nearby Connections using `P2P_CLUSTER` for peer discovery; an optional local Wi-Fi socket transport using Android NSD.
- Explicit pairing confirmation before task or image payloads are transferred.
- Leased jobs, retries, Room transactions, and SHA-256 result verification to handle interrupted or duplicated work.
- On-device ML Kit text recognition for Latin and Devanagari, plus image preprocessing and text cleanup.
- Thermal- and battery-aware throttling.
- A visual workflow DAG composer and a discrete-event simulation / experimentation layer.

**Technical stack:** Kotlin 2.0 · Jetpack Compose · Room · DataStore · Google Nearby Connections · Android NSD · ML Kit.

Repository: **[Vaidik04/NodeMeld](https://github.com/Vaidik04/NodeMeld)**.

### [ResilTrace](https://github.com/Vaidik04/ResilTrace) — test what happens when the app breaks

**Question:** how do you prove an Android app recovered correctly, rather than merely checking that a success message appeared?

ResilTrace is a local-first reliability testing framework. A test scenario defines user actions, injected failures, and invariants. The runner drives the app, observes device and application state, restores the environment, and saves a reproducible evidence bundle.

The parts I find most interesting:

- Four fault labs: **offline/network, lifecycle, power, and permissions**.
- YAML scenarios with seeds, steps, waits, and assertions.
- ADB / UI automation, Android instrumentation probes, system logs, and a local backend fixture.
- A LIFO cleanup stack so device mutations have a corresponding restoration step.
- Reports with timelines, screenshots, redacted logs, JSON results, and replay information.

It intentionally distinguishes four outcomes: `PASS`, `FAIL`, `INCONCLUSIVE`, and `UNSUPPORTED`. A test that could not verify an invariant should not quietly become a pass.

**Technical stack:** Python 3.11+ · Pytest · YAML · ADB · Maestro / UI Automator · Kotlin probe SDK.

Repository: **[Vaidik04/ResilTrace](https://github.com/Vaidik04/ResilTrace)**.

### [Q-Transit Nexus](https://github.com/Vaidik04/q-transit-nexus) — traffic digital twin and route optimisation

A multimodal traffic simulation and optimisation project built around a practical question: what happens to a transport network when an incident occurs and the system responds?

The repository combines a SUMO / TraCI simulation layer, a versioned digital-twin state, traffic prediction, an adaptive discrete quantum-inspired particle-swarm optimiser, route application, signal control, and before/after metrics.

The codebase includes:

- SUMO scenarios for normal flow, accidents, congestion, emergency priority, and recovery.
- A digital-twin state containing road edges, vehicles, buses, signals, incidents, and EV state of charge.
- Route and signal application through TraCI.
- An ML prediction module with temporal feature engineering, lag and rolling features, and leakage-prevention tests.
- Baseline and optimiser experiments, with CSV / JSON result artifacts.

**A result I can show:** the repository's current LightGBM traffic-prediction baseline reports the following held-out results on its **synthetic traffic dataset**. The split is chronological, not randomly shuffled.

<div align="center">
  <img src="./assets/diagrams/q-transit-baseline.svg" width="100%" alt="Q-Transit LightGBM baseline MAPE and R squared metrics for five, ten, and fifteen minute horizons" />
</div>

These are model-evaluation results from the repository, not measurements from live city traffic or a deployed routing service.

Repository: **[Vaidik04/q-transit-nexus](https://github.com/Vaidik04/q-transit-nexus)**.

<div align="center">
  <img src="./assets/diagrams/engineering-systems.svg" width="100%" alt="System flows for NodeMeld, ResilTrace, and Q-Transit Nexus" />
</div>

## Another product with a different problem space

### [VaidikRatnam](https://vaidikratnam.com)

A digital presence for my family's jewellery and gemstone business. It brings together jewellery, gemstone guidance, and astrology-related services. Working on it has taught me to think about digital trust, domain knowledge, and the people behind a business—not just the software interface.

## Research direction

### HARP-GPU — History-Aware Runtime Prediction for GPU Workloads

A research direction I'm developing around one question: can recent workload history help predict GPU runtime when frequency and operating conditions change?

It connects workload feature engineering, runtime prediction, GPU performance behaviour, and energy-aware computing. I'm keeping it separate from my released products while the problem formulation and evaluation methodology develop.

## The tools I use

| Area | Tools |
|---|---|
| **Primary languages** | Kotlin, Python, Java, TypeScript, JavaScript, SQL |
| **Android** | Jetpack Compose, Room, Coroutines, StateFlow, WorkManager, Hilt, Gradle |
| **Web / backend** | React, Next.js, Tailwind CSS, FastAPI, Flask, Django |
| **AI / vision** | OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow, PyTorch |
| **Data / security** | SQLite, SQLCipher, Android Keystore, local file storage |
| **Simulation / optimisation** | SUMO, TraCI, OpenStreetMap / OSMnx, PSO / QPSO variants |

I don't claim equal depth in every tool. The repositories above show where I've used them and what I built with them.

## How I like to engineer

- **Model the real workflow before modelling the UI.**
- **Keep sensitive records local when the product does not need a server.**
- **Treat retries, process death, backups, and interrupted writes as normal design cases.**
- **Use a test that checks state, not just a test that checks a screen.**
- **Make research results reproducible and label synthetic data as synthetic.**
- **Prefer a small, complete, maintainable system over a large feature list that only works in a demo.**

## Current focus

- Improving the reliability and usefulness of **Girvi, JewelBill, and AdvoKosh**.
- Extending **ResilTrace** as a reproducible Android failure-testing tool.
- Exploring task coordination and device-aware execution in **NodeMeld**.
- Continuing the **Q-Transit** optimisation and prediction experiments.
- Developing the research question and evaluation plan for **HARP-GPU**.

## Find the work

| Repository / site | Why open it |
|---|---|
| [ResilTrace](https://github.com/Vaidik04/ResilTrace) | Android fault injection, recovery verification, reproducible reports |
| [NodeMeld](https://github.com/Vaidik04/NodeMeld) | Peer-to-peer Android task execution and on-device OCR |
| [JewelBill](https://github.com/Vaidik04/JewelBill) | Jewellery billing and offline shop-management workflows |
| [AdvoKosh](https://github.com/Vaidik04/AdvoKosh) | Local-first legal practice management and encrypted data |
| [Q-Transit Nexus](https://github.com/Vaidik04/q-transit-nexus) | Digital twin simulation, traffic prediction, and optimisation |
| [Portfolio](https://github.com/Vaidik04/Portfolio) | Selected builds, product case studies, and engineering archive |

---

<p align="center">
  <strong>Still learning. Still shipping. Keeping the engineering honest.</strong><br/>
  <sub>Portfolio · <a href="https://vaidikgandhi.vercel.app">vaidikgandhi.vercel.app</a> &nbsp;·&nbsp; Product studio · <a href="https://vaidiktech.app">vaidiktech.app</a></sub>
</p>
