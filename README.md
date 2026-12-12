<div align="center">
  <img src="./assets/profile-banner.png" alt="Vaidik Gandhi — software developer and independent product builder" width="100%" />
</div>

<div align="center">
  <a href="https://vaidikgandhi.vercel.app">Portfolio</a>
  &nbsp;·&nbsp;
  <a href="https://vaidiktech.app">VaidikTech</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/Vaidik04">GitHub</a>
  &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LinkedIn</a>
  &nbsp;·&nbsp;
  <a href="mailto:vaidik.gandhi1@gmail.com">Email</a>
</div>

<p align="center">
  <em>I build software around real workflows — and care about what happens after the demo.</em>
</p>

---

## A little about me

Hey, I'm **Vaidik** — a Computer Science & Engineering student specialising in **Artificial Intelligence & Machine Learning** at **LNCT, Bhopal, India**, and an independent developer building products through **VaidikTech**.

I like the part of software engineering that starts before the first screen: understanding how someone actually works, finding the awkward or unreliable parts of that workflow, and deciding what technology is genuinely useful. I build Android and web applications, and I keep exploring questions around dependable mobile software, peer-to-peer computing, and applied AI.

My projects may look different on the surface, but they share a common thread: **make technology useful in the real world, including when conditions aren't ideal.**

<div align="center">
  <img src="./assets/engineering-map.svg" alt="My engineering interests: useful products, reliable mobile systems, distributed computing, and applied AI" width="100%" />
</div>

## Products I've built

These are user-facing products developed under **[VaidikTech](https://vaidiktech.app)**. I care about the details that make specialised software fit the work people already do.

<table>
  <tr>
    <td width="33%" valign="top">
      <h3><a href="https://play.google.com/store/apps/details?id=com.girvi.app">Girvi</a></h3>
      <p><strong>Records for pledge and girvi businesses</strong></p>
      <p>Customer profiles, pledged-item records, loan details, interest, renewals, top-ups, partial payments, and transaction history — designed around offline access to essential business information.</p>
      <p><a href="https://play.google.com/store/apps/details?id=com.girvi.app">View on Google Play ↗</a></p>
    </td>
    <td width="34%" valign="top">
      <h3><a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">JewelBill</a></h3>
      <p><strong>Billing and shop workflows for jewellers</strong></p>
      <p>GST invoices and estimates, metal-weight calculations, old-gold exchange, customer dues, PDF sharing, printing, and wider workflows for inventory, HUID, karigar, repairs, and daybook records.</p>
      <p><a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">View on Google Play ↗</a></p>
    </td>
    <td width="33%" valign="top">
      <h3><a href="https://play.google.com/store/apps/details?id=com.vakalat.app">AdvoKosh</a></h3>
      <p><strong>Practice organisation for advocates</strong></p>
      <p>Matters, client records, court diary, hearing schedules, notices, fee tracking, legal references, and document organisation, with a local-first product direction.</p>
      <p><a href="https://play.google.com/store/apps/details?id=com.vakalat.app">View on Google Play ↗</a></p>
    </td>
  </tr>
</table>

Building for specific professions has changed how I think about product development. A jeweller's billing workflow, a pledge business's ledger, and an advocate's court diary are not generic CRUD screens. The domain rules, vocabulary, and small daily habits are the product.

## Engineering projects

### [ResilTrace](https://github.com/Vaidik04/ResilTrace)
**Android reliability testing and recovery verification**

A successful button tap doesn't prove that an app saved data safely or recovered correctly. ResilTrace explores repeatable testing of Android behaviour when network access changes, an app is backgrounded or killed, Doze affects execution, or permissions change.

The project brings together a Python CLI, YAML-defined scenarios, fault injection, Android instrumentation, system probes, and run evidence such as logs, screenshots, timelines, and reports. It distinguishes `PASS`, `FAIL`, `INCONCLUSIVE`, and `UNSUPPORTED` rather than treating every test run as a simple yes/no.

**The question behind it:** can an app demonstrate that it recovered correctly, rather than merely looking fine in a happy-path demo?

### [NodeMeld](https://github.com/Vaidik04/NodeMeld)
**Peer-to-peer task execution across nearby Android devices**

NodeMeld explores whether nearby Android phones can cooperate on useful work without sending every task to a remote server. A coordinator distributes work to peer devices; document OCR is the initial workload, while coordination and resilience are the deeper engineering challenges.

Areas explored include peer discovery and pairing, coordinator/worker roles, task states and retries, on-device OCR, duplicate-completion protection, device-aware scheduling, and workflow simulation.

**The question behind it:** could devices around us become a small, cooperative computing layer?

### [AI Disaster Response](https://github.com/Vaidik04/AIDisasterSOS_app)
**An applied-AI emergency-response prototype**

An earlier project combining SOS communication, rescue-team workflows, voice input, and computer-vision experiments. It was an opportunity to explore how mobile applications and AI-assisted signals might support a time-sensitive response workflow.

## Research & experiments

These are directions I'm investigating, not claims of completed products or proven research results.

- **Q-Transit Nexus** — a quantum-inspired approach to traffic and multimodal route optimisation. The exploration includes vehicle-routing concepts, QPSO-style methods, traffic simulation, and OpenStreetMap-based road networks.
- **HARP-GPU** — *History-Aware Runtime Prediction for GPU Workloads*. Exploring whether recent workload history can help predict runtime under dynamic GPU frequency scaling.
- **Computer vision** — practical experiments with OpenCV, MediaPipe, object detection, gesture interaction, and image processing.

## Technologies I use

I don't treat a technology list as a scoreboard. These are tools I've worked with across projects, with different levels of depth and in different contexts.

| Area | Tools and technologies |
|---|---|
| Languages | Kotlin, Python, Java, TypeScript, JavaScript, SQL, C, C++ |
| Android | Android SDK, Jetpack Compose, Room, MVVM, Coroutines, StateFlow, WorkManager, Gradle |
| Web | React, Next.js, HTML, CSS, Tailwind CSS |
| Backend | FastAPI, Flask, Django, REST APIs |
| AI / vision | OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow, PyTorch |
| Data | SQLite, Room, SQLCipher, relational databases, local file storage |
| Tools | Git, GitHub, Android Studio, VS Code |
| Simulation | SUMO, OpenStreetMap / OSMnx workflows, numerical optimisation libraries |

## How I approach building

<div align="center">
  <img src="./assets/build-loop.svg" alt="My build loop: understand the problem, build a useful slice, verify failure paths, and improve from feedback" width="100%" />
</div>

- **Start with the workflow.** Understand the user's task before deciding what the interface should look like.
- **Design for constraints.** Connectivity, privacy, device performance, cost, and existing habits are part of the problem.
- **Complete a vertical slice.** A small end-to-end feature is more valuable than a large collection of unfinished screens.
- **Test what can go wrong.** Think about interrupted writes, duplicate actions, process death, invalid input, backups, and recovery.
- **Use architecture with intent.** Complexity should make a system safer, clearer, or easier to evolve.
- **Keep learning from reality.** Feedback and repeatable tests should influence the next iteration.

## Beyond the code

### [VaidikRatnam](https://vaidikratnam.com)
A digital presence for my family's jewellery and gemstone business, bringing together jewellery, gemstone guidance, and astrology-related services. Working around a real business has helped me appreciate the role of trust, expertise, and customer relationships in product design.

### [Personal portfolio](https://vaidikgandhi.vercel.app)
A broader overview of selected projects, experiments, and the ideas behind them.

## What I'm focused on now

- Improving the usefulness and quality of **Girvi, JewelBill, and AdvoKosh**.
- Making **ResilTrace** more reproducible and useful for Android reliability testing.
- Exploring distributed execution and device-aware coordination through **NodeMeld**.
- Learning more about dependable systems, optimisation, GPU performance, and applied AI.

## Let's connect

I'm interested in thoughtful conversations with developers, founders, researchers, and people building practical technology — especially around Android, local-first software, applied AI, distributed systems, and product engineering.

- **Portfolio:** [vaidikgandhi.vercel.app](https://vaidikgandhi.vercel.app)
- **VaidikTech:** [vaidiktech.app](https://vaidiktech.app)
- **GitHub:** [@Vaidik04](https://github.com/Vaidik04)
- **LinkedIn:** [Vaidik Gandhi](https://www.linkedin.com/in/vaidik-gandhi-395b11378)
- **Email:** [vaidik.gandhi1@gmail.com](mailto:vaidik.gandhi1@gmail.com)

---

<p align="center">
  <em>Still learning. Still building. Making each version more useful and more dependable.</em>
</p>
