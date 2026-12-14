<div align="center">
  <img src="./assets/brand/hero.svg" alt="Vaidik Gandhi engineering workspace" width="100%" />
  <h1>Vaidik Gandhi</h1>
  <p><strong>Software Developer · Independent Product Builder · AI &amp; ML Student</strong></p>
  <p>Building useful software, exploring dependable systems, and learning by shipping.</p>
  <p>
    <a href="https://vaidikgandhi.vercel.app">PORTFOLIO</a> &nbsp;·&nbsp;
    <a href="https://vaidiktech.app">VAIDIKTECH</a> &nbsp;·&nbsp;
    <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LINKEDIN</a> &nbsp;·&nbsp;
    <a href="mailto:vaidik.gandhi1@gmail.com">EMAIL</a>
  </p>
  <p><em>Build carefully. Test honestly. Keep exploring.</em></p>
</div>

---

## About

I'm a B.Tech student in **Computer Science &amp; Engineering (Artificial Intelligence &amp; Machine Learning)** at **LNCT, Bhopal**, and an independent developer building products through **VaidikTech**.

I enjoy carrying a problem from a real workflow through to a working product: understanding the domain, shaping the experience, choosing an architecture, building it, and checking what happens outside the happy path. Most of my hands-on work is around Android and local-first software, with ongoing experiments in reliability engineering, peer-to-peer systems, computer vision, and optimisation.

I don't want to build software just to demonstrate a framework. I want to understand the problem well enough to make the software genuinely useful.

## What I work on

<div align="center">
  <img src="./assets/engineering/systems-map.svg" alt="Engineering projects across Android reliability, peer-to-peer mobile computing, and applied AI" width="100%" />
</div>

- **Product engineering** — focused software for specific professional workflows.
- **Android &amp; local-first systems** — Kotlin, Jetpack Compose, Room, offline workflows, and device capabilities.
- **Reliability engineering** — fault injection, recovery checks, instrumentation, and reproducible evidence.
- **Distributed mobile computing** — peer discovery, task coordination, scheduling, and local execution.
- **Applied AI &amp; optimisation** — computer vision, routing, simulation, and workload-aware prediction.

## Products / VaidikTech

I build focused software for people whose daily work doesn't always fit generic tools. These products have different users and domain rules, but share one principle: start with the workflow, not the feature checklist.

<div align="center">
  <img src="./assets/products/ecosystem.svg" alt="VaidikTech ecosystem: Girvi, JewelBill, and AdvoKosh" width="100%" />
</div>

| Product | Who it's for | What it helps with |
|---|---|---|
| **[Girvi](https://play.google.com/store/apps/details?id=com.girvi.app)** | Pledge / girvi businesses | Customer and pledged-item records, loan details, interest, renewals, top-ups, partial payments, and transaction history, with an offline-first approach. |
| **[JewelBill](https://vaidiktech.app)** | Jewellers and jewellery retailers | Jewellery billing, GST invoices and estimates, metal-weight calculations, old-gold exchange, customer dues, printing, and shop-management workflows. |
| **[AdvoKosh](https://vaidiktech.app)** | Independent advocates | Matters, clients, court diary, hearing schedules, notices, fee tracking, and document organisation, with a local-first direction. |

A jeweller's billing process, a pledge business's ledger, and an advocate's case diary are not interchangeable CRUD screens. The language, calculations, records, and daily habits are part of the product.

Explore the products at **[vaidiktech.app](https://vaidiktech.app)**.

## Engineering / selected work

### [ResilTrace](https://github.com/Vaidik04/ResilTrace)
**Android reliability testing and recovery verification**

A screen that says *Saved* doesn't prove that data survived a dropped connection or process restart. ResilTrace explores repeatable ways to test Android apps when network access changes, an app is backgrounded or killed, Doze affects execution, or permissions change.

- Python CLI with declarative YAML scenarios.
- Fault labs for network, lifecycle, power, and permission conditions.
- Android instrumentation and system-level probes to verify state beyond the UI.
- Reproducible evidence: logs, screenshots, timelines, and reports.
- Explicit `PASS`, `FAIL`, `INCONCLUSIVE`, and `UNSUPPORTED` outcomes.

**The question behind it:** can an app show that it recovered correctly, rather than merely passing a happy-path test?

### [NodeMeld](https://github.com/Vaidik04/NodeMeld)
**Peer-to-peer task execution across nearby Android devices**

NodeMeld explores whether nearby Android phones can cooperate on useful work without relying on a cloud backend. One device can coordinate a workload while other devices contribute local processing capacity. Document OCR is the starting workload; distributed coordination is the deeper problem.

- Nearby device discovery, pairing, and peer-to-peer communication.
- Coordinator / worker roles, task states, leases, retries, and result verification.
- On-device OCR and image preprocessing.
- Device-aware scheduling that considers battery and thermal constraints.
- Workflow DAGs and a discrete-event simulation layer.

**The question behind it:** could the devices around us become a small cooperative computing layer?

### [AI Disaster Response](https://github.com/Vaidik04/AIDisasterSOS_app)
**Applied-AI emergency-response prototype**

An earlier project exploring SOS communication, rescue-team workflows, voice input, and computer-vision-assisted situational awareness. It helped me learn about bringing mobile interfaces, backend services, and ML components together in a time-sensitive setting.

## Research / open questions

These are research and prototype directions, not claims of finished products or proven results.

<div align="center">
  <img src="./assets/research/research-board.svg" alt="Research directions: Q-Transit Nexus and HARP-GPU" width="100%" />
</div>

- **Q-Transit Nexus** — investigating quantum-inspired optimisation for traffic and multimodal routing, including vehicle-routing concepts, QPSO-style methods, SUMO simulation, and OpenStreetMap-based road networks.
- **HARP-GPU** — *History-Aware Runtime Prediction for GPU Workloads*. Exploring whether recent workload history can improve runtime prediction under dynamic GPU frequency scaling.
- **Computer vision experiments** — practical work involving OpenCV, MediaPipe, ML Kit, object detection, gesture interaction, and image processing.

I keep these investigations separate from released products. A research question needs evidence before it becomes a product claim.

## Technologies I use

I choose tools based on the problem. This is a snapshot of technologies I've used across projects and experiments, not a claim of equal depth in every tool.

| Area | Technologies |
|---|---|
| **Languages** | Kotlin, Python, Java, TypeScript, JavaScript, SQL, C, C++ |
| **Android** | Android SDK, Jetpack Compose, Room, MVVM, Coroutines, StateFlow, WorkManager, Gradle |
| **Web** | React, Next.js, HTML, CSS, Tailwind CSS |
| **Backend** | FastAPI, Flask, Django, REST APIs |
| **AI / vision** | OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow, PyTorch |
| **Data / storage** | SQLite, Room, SQLCipher, relational databases, local file storage |
| **Tools** | Git, GitHub, Android Studio, VS Code |
| **Simulation** | SUMO, OpenStreetMap / OSMnx workflows, numerical optimisation libraries |

## How I build

<div align="center">
  <img src="./assets/engineering/build-loop.svg" alt="Engineering loop: understand, build, verify, and iterate" width="100%" />
</div>

- **Understand the workflow first.** Find out what someone is trying to do before deciding what the interface should look like.
- **Treat constraints as design inputs.** Connectivity, privacy, device performance, cost, and existing habits matter.
- **Finish a vertical slice.** An end-to-end workflow is more useful than a long list of unfinished features.
- **Test failure paths.** Think about interrupted writes, duplicate actions, process death, invalid input, backups, and recovery.
- **Keep complexity accountable.** Architecture should make the system safer, clearer, or easier to evolve.
- **Improve from evidence.** Real usage, feedback, and repeatable tests should change what gets built next.

## Recent public activity

This graphic is generated from public GitHub events by a workflow in this repository. It refreshes daily and can also be run manually from the **Actions** tab.

<div align="center">
  <img src="./assets/dashboard/activity.svg" alt="Recent public GitHub activity, updated by GitHub Actions" width="100%" />
</div>

## Beyond the code

- **[VaidikRatnam](https://vaidikratnam.com)** — a digital presence for my family's jewellery and gemstone business. Working around a real business gives me a perspective on the trust, expertise, and relationships behind the product.
- **[Personal portfolio](https://vaidikgandhi.vercel.app)** — a broader archive of selected projects, experiments, and the ideas behind them.

## Current focus

- Making **Girvi, JewelBill, and AdvoKosh** more useful and dependable for their users.
- Improving **ResilTrace** as a reproducible Android reliability-testing tool.
- Exploring local distributed execution through **NodeMeld**.
- Building stronger foundations in distributed systems, optimisation, GPU computing, and applied AI.

## Find me around the web

<div align="center">
  <a href="https://vaidikgandhi.vercel.app">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://vaidiktech.app">VaidikTech</a> &nbsp;·&nbsp;
  <a href="https://github.com/Vaidik04">GitHub</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:vaidik.gandhi1@gmail.com">Email</a>
</div>

<p align="center"><em>Build carefully. Test honestly. Keep exploring.</em></p>
