<h1 align="center">Vaidik Gandhi</h1>

<p align="center">
  <strong>Independent Developer · Product Builder · B.Tech CSE (AI & ML)</strong>
  <br />
  I build practical software for real workflows — and care about what happens after the demo.
</p>

<p align="center">
  <a href="https://vaidikgandhi.vercel.app">Portfolio</a>
  &nbsp;·&nbsp;
  <a href="https://vaidiktech.app">VaidikTech</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/Vaidik04">GitHub</a>
  &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LinkedIn</a>
  &nbsp;·&nbsp;
  <a href="mailto:vaidik.gandhi1@gmail.com">Email</a>
</p>

---

## A little about me

Hey, I'm Vaidik. I'm studying **Computer Science & Engineering (Artificial Intelligence & Machine Learning)** at **LNCT, Bhopal, India**, while building and publishing software independently through **VaidikTech**.

I enjoy the full process of making software: understanding a user's day-to-day problem, working out the data and architecture, building the product, and finding the weak spots before they become someone else's problem.

That has taken me in a few connected directions. I've built Android apps for specialised business workflows, explored ways for nearby phones to share work without relying on a cloud server, and started building tools to test how mobile apps behave when connectivity, power, or process state changes unexpectedly.

I don't want my work to be defined by a list of frameworks. I'd rather be known for understanding a problem, making sensible engineering decisions, and delivering something people can actually use.

## Products

I build focused applications for people whose workflows are often poorly served by generic software. These products are part of **[VaidikTech](https://vaidiktech.app)**.

### [Girvi](https://play.google.com/store/apps/details?id=com.girvi.app)
**Offline-first records for pledge and girvi businesses**

Girvi helps users manage customers, pledged items, loan records, interest, renewals, top-ups, partial payments, and transaction history. The product is designed around a simple requirement: essential business records should remain accessible even when an internet connection is not.

[View on Google Play](https://play.google.com/store/apps/details?id=com.girvi.app)

### [JewelBill](https://play.google.com/store/apps/details?id=com.jewellery.invoice)
**Billing and day-to-day workflows for jewellery businesses**

JewelBill is built for jewellery retailers and goldsmiths. Its workflows include GST invoices and estimates, metal-weight calculations, old-gold exchange, customer dues, PDF sharing, and thermal printing, alongside broader shop-management features such as inventory, HUID, karigar, repair jobs, and daybook records.

[View on Google Play](https://play.google.com/store/apps/details?id=com.jewellery.invoice)

### [AdvoKosh](https://play.google.com/store/apps/details?id=com.vakalat.app)
**Offline-first practice management for advocates**

AdvoKosh brings together the everyday administrative work of a legal practice: matters, client records, a court diary, hearing schedules, notices, fee tracking, legal reference tools, and document organisation. Its direction is deliberately local-first, with attention to keeping professional records under the user's control.

[View on Google Play](https://play.google.com/store/apps/details?id=com.vakalat.app)

Building these products has taught me that domain details matter. A ledger is not just a form with a database behind it; billing is not just adding up line items; and a practice-management app has to reflect how advocates actually organise their work. The workflow should shape the software — not the other way around.

## Engineering projects

These are the projects where I explore reliability, distributed work, local execution, and the behaviour of software under constraints.

### [ResilTrace](https://github.com/Vaidik04/ResilTrace)
**Android reliability testing and recovery verification**

A test that taps **Save** and sees a success message has not necessarily proved that the data survived. ResilTrace is a local-first framework for testing what happens when an Android app loses connectivity, is backgrounded or killed, enters Doze, or has a permission changed — and then checking whether it recovers correctly.

The project combines:

- A Python CLI with declarative YAML test scenarios.
- Fault injection for network, lifecycle, power, and permission conditions.
- UI automation with Android instrumentation and system-level probes.
- Checks against application state, not only what the screen displays.
- Reproducible run evidence, including logs, screenshots, timelines, and reports.
- Explicit `PASS`, `FAIL`, `INCONCLUSIVE`, and `UNSUPPORTED` outcomes.

I'm particularly interested in the difference between an app that appears to work and one that can demonstrate that it recovered safely.

### [NodeMeld](https://github.com/Vaidik04/NodeMeld)
**Peer-to-peer task execution across nearby Android devices**

NodeMeld explores whether nearby Android phones can cooperate on useful work without sending every task to a remote server. One device coordinates jobs while other devices contribute local processing capacity. Document OCR is the starting workload; coordinating the devices reliably is the larger engineering challenge.

The project explores:

- Nearby-device discovery, pairing, and peer-to-peer communication.
- Coordinator and worker roles, task states, leases, and retries.
- On-device OCR and image preprocessing with ML Kit.
- Result verification and protection against duplicate completion.
- Scheduling that considers battery and thermal constraints.
- DAG-based workflows and a discrete-event simulation layer.

I'm using NodeMeld to learn more about distributed execution, mobile networking, fault tolerance, and the trade-offs of building cooperative systems from resource-constrained devices.

### [AI Disaster Response](https://github.com/Vaidik04/AIDisasterSOS_app)
**An applied-AI emergency-response prototype**

An earlier project exploring SOS communication, rescue workflows, voice input, and computer-vision-assisted situational awareness. It brought together application development, backend components, and machine-learning experiments around a time-sensitive problem.

## Research directions

Some ideas need experiments and evidence before they should be presented as products. These are research and prototype directions I'm exploring — not claims of production deployments or completed research results.

- **Q-Transit Nexus** — investigating quantum-inspired optimisation for multimodal route selection under changing traffic conditions, with vehicle-routing concepts, QPSO-style methods, and traffic simulation tools such as SUMO and OpenStreetMap-based workflows.
- **HARP-GPU** — *History-Aware Runtime Prediction for GPU Workloads*. Exploring whether recent workload history can improve runtime prediction when GPU frequency changes dynamically. The topic connects machine learning, GPU computing, and energy-aware performance analysis.
- **Computer-vision experiments** — smaller builds involving OpenCV, MediaPipe, gesture-based interaction, virtual input devices, and image processing.

## Other work

### [VaidikRatnam](https://vaidikratnam.com)
A digital presence for my family's jewellery and gemstone business. The work brings together jewellery, gemstone guidance, and astrology-related services. It has also given me a useful product perspective: software for a real business must represent its people, expertise, customer relationships, and the trust behind the service.

### [My portfolio](https://vaidikgandhi.vercel.app)
My portfolio brings together selected projects and experiments, with more context about the ideas and engineering behind them. It is the best place to browse a wider selection of my work.

## Technologies I work with

I choose tools based on the problem. This is a snapshot of technologies I've used across projects; it isn't a claim that I use every tool in production or have the same depth in all of them.

- **Languages:** Kotlin, Python, Java, TypeScript, JavaScript, SQL, C, and C++.
- **Android:** Android SDK, Jetpack Compose, Room, MVVM, Coroutines, StateFlow, WorkManager, and Gradle.
- **Web:** React, Next.js, HTML, CSS, and Tailwind CSS.
- **Backend:** FastAPI, Flask, Django, and REST APIs.
- **AI and computer vision:** OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow, and PyTorch.
- **Data and storage:** SQLite, Room, SQLCipher, relational databases, and local file storage.
- **Tools:** Git, GitHub, Android Studio, VS Code, and the Android toolchain.
- **Simulation and optimisation:** SUMO, OpenStreetMap / OSMnx workflows, and numerical optimisation libraries.

## How I like to build

- **Start with the workflow.** Understand what a person is trying to get done before designing the screens.
- **Respect constraints.** Connectivity, privacy, device performance, cost, and existing habits are part of the problem — not edge cases to ignore.
- **Finish a complete slice.** One end-to-end workflow that works is more useful than a large feature list that only works in a demo.
- **Test failure paths.** Think about interrupted writes, duplicate actions, process death, invalid input, backups, and recovery.
- **Keep complexity accountable.** Architecture should make a product safer or easier to evolve. It should not exist just to sound impressive.
- **Learn from use.** Feedback, real usage, and repeatable tests should change what I build next.

## What I'm focused on

- Improving the quality and usefulness of **Girvi, JewelBill, and AdvoKosh**.
- Making **ResilTrace** a more reproducible way to test Android failure and recovery behaviour.
- Taking **NodeMeld** further as an experiment in peer-to-peer coordination and device-aware execution.
- Learning more about distributed systems, optimisation, GPU performance, and dependable software architecture.

## Education

**B.Tech — Computer Science & Engineering (Artificial Intelligence & Machine Learning)**  
Lakshmi Narain College of Technology (LNCT), Bhopal, India.

My coursework and independent learning include programming, object-oriented development, databases, discrete mathematics, and machine learning. I learn best by turning concepts into working software and then examining where the first version falls short.

## Get in touch

I'm always interested in thoughtful conversations with developers, founders, researchers, and people working on practical technology — particularly Android, local-first software, applied AI, distributed systems, and product engineering.

- **Portfolio:** [vaidikgandhi.vercel.app](https://vaidikgandhi.vercel.app)
- **VaidikTech:** [vaidiktech.app](https://vaidiktech.app)
- **GitHub:** [@Vaidik04](https://github.com/Vaidik04)
- **LinkedIn:** [Vaidik Gandhi](https://www.linkedin.com/in/vaidik-gandhi-395b11378)
- **Email:** [vaidik.gandhi1@gmail.com](mailto:vaidik.gandhi1@gmail.com)

---

<p align="center">
  <em>Still learning. Still building. Making each version more useful and more dependable.</em>
</p>
