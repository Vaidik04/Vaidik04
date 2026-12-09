<div align="center">
  <img
    src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,55:134E4A,100:0F766E&height=190&section=header&text=Vaidik%20Gandhi&fontSize=48&fontColor=F8FAFC&fontAlignY=38&desc=Software%20Developer%20%7C%20Independent%20Product%20Builder%20%7C%20AI%20%26%20ML%20Student&descSize=16&descAlignY=61"
    width="100%"
    alt="Vaidik Gandhi — Software Developer, Independent Product Builder, AI and ML Student"
  />

  <p>
    <a href="https://vaidikgandhi.vercel.app">
      <img src="https://img.shields.io/badge/Portfolio-Visit-111827?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" />
    </a>
    <a href="https://vaidiktech.app">
      <img src="https://img.shields.io/badge/VaidikTech-Products-0F766E?style=for-the-badge&logo=android&logoColor=white" alt="VaidikTech" />
    </a>
    <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">
      <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
    </a>
    <a href="mailto:vaidik.gandhi1@gmail.com">
      <img src="https://img.shields.io/badge/Email-Get%20in%20touch-BB4B45?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
    </a>
  </p>

  <p><em>I build software around real workflows — and enjoy figuring out what makes it dependable.</em></p>
</div>

---

## A bit about me

Hey, I'm Vaidik — a B.Tech student in **Computer Science & Engineering (Artificial Intelligence & Machine Learning)** at **LNCT, Bhopal, India**, and an independent developer building products through **VaidikTech**.

I enjoy taking an idea beyond the demo: understanding the person who will use it, working out the data and architecture, building the actual product, and then testing what happens when conditions are less than perfect.

A lot of my work has a common thread: **software should be useful in the environment where people actually work.** That might mean an Android app that keeps working without internet, a jewellery billing workflow that understands metal weights and old-gold exchange, or a testing tool that checks whether an app really recovers after a process is killed.

I work mostly with Android, Kotlin, Python and web technologies. I'm also interested in applied AI, distributed systems, reliability engineering, optimisation and the lower-level details behind software behaviour.

> I care less about how many tools a project uses and more about whether the finished thing solves the problem it started with.

## What I'm building

### VaidikTech — independent software products

**[VaidikTech](https://vaidiktech.app)** is the product brand through which I build and publish focused applications for everyday business and professional work. The products are deliberately shaped around specific users instead of trying to be generic software for everyone.

<table>
  <tr>
    <td width="33%" valign="top">
      <h3><a href="https://play.google.com/store/apps/details?id=com.girvi.app">Girvi</a></h3>
      <p><strong>Loan and pledge record management</strong></p>
      <p>An offline-first Android app for girvi shops, pawn businesses and jewellery operators. It helps manage customers, pledged items, loan records, interest, renewals, top-ups, partial payments and transaction history.</p>
      <p><a href="https://play.google.com/store/apps/details?id=com.girvi.app">Google Play ↗</a></p>
    </td>
    <td width="33%" valign="top">
      <h3><a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">JewelBill</a></h3>
      <p><strong>Jewellery billing and shop workflows</strong></p>
      <p>Built for jewellery retailers and goldsmiths. It brings together GST invoices, estimates, metal-weight and old-gold calculations, customer dues, PDF sharing and thermal printing, with broader inventory, HUID, workshop and daybook workflows.</p>
      <p><a href="https://play.google.com/store/apps/details?id=com.jewellery.invoice">Google Play ↗</a></p>
    </td>
    <td width="33%" valign="top">
      <h3><a href="https://play.google.com/store/apps/details?id=com.vakalat.app">AdvoKosh</a></h3>
      <p><strong>Offline practice management for advocates</strong></p>
      <p>A digital chamber diary for Indian advocates: matters and case files, court diary, client intake, conflict checks, legal notice tracking, fee and client ledgers, statutory reference tools and a locally encrypted document vault.</p>
      <p><a href="https://play.google.com/store/apps/details?id=com.vakalat.app">Google Play ↗</a></p>
    </td>
  </tr>
</table>

These products have taught me that domain knowledge matters as much as code. A useful billing flow, a trustworthy ledger or a practical court diary comes from understanding the details of the work — not just putting forms on a screen.

## Engineering projects

These are the projects where I spend time exploring architecture, system behaviour and problems that are harder to solve with a straightforward CRUD application.

### [ResilTrace](https://github.com/Vaidik04/ResilTrace)
**Android reliability testing and recovery verification**

A test that taps **Save** and sees a success message has not necessarily proved that the data was saved safely. ResilTrace is my attempt to test the part that is usually harder to see: how an Android app behaves when connectivity disappears, the process is stopped, the device enters Doze, or permissions change.

The project brings together:

- A Python CLI and declarative YAML test scenarios.
- Fault injection for network, lifecycle, power and permission conditions.
- UI automation plus Android instrumentation and system-level probes.
- Checks against real application state, rather than relying only on what the UI displays.
- Reproducible evidence: logs, screenshots, timelines and HTML reports.
- Explicit outcomes — `PASS`, `FAIL`, `INCONCLUSIVE` and `UNSUPPORTED` — so missing evidence is not mistaken for success.

**What interests me here:** test reproducibility, failure injection, Android internals, observability and proving recovery instead of assuming it.

### [NodeMeld](https://github.com/Vaidik04/NodeMeld)
**Peer-to-peer task execution across nearby Android devices**

NodeMeld explores a simple question: can nearby Android phones cooperate on useful work without sending everything to a remote server?

One device can coordinate tasks while other devices contribute local processing capacity. Document OCR is the starting workload, but the more interesting engineering challenge is coordinating devices that have limited battery, changing thermal conditions and unreliable connections.

The implementation explores:

- Nearby device discovery, pairing and local peer communication.
- Coordinator and worker roles with task states, leases and retry handling.
- On-device OCR and image preprocessing using ML Kit.
- Result verification and protection against duplicate task completion.
- Scheduling that considers device constraints such as battery and thermal state.
- DAG-based workflows and a discrete-event simulation / experimentation layer.

**What interests me here:** distributed execution, mobile networking, local processing, fault tolerance and the trade-offs of treating phones as a small cooperative computing environment.

### [AI Disaster Response](https://github.com/Vaidik04/AIDisasterSOS_app)
**An earlier applied-AI project**

An emergency-response prototype exploring SOS communication, rescue workflows, voice input and computer-vision-assisted situational awareness. It was an early opportunity to bring together application development, backend services and ML components around a time-sensitive problem.

## Research directions and experiments

Not every idea needs to become an app. Some are better treated as research questions first — with assumptions to test, models to compare and limitations to understand.

| Project | Question I'm exploring | Area |
|---|---|---|
| **Q-Transit Nexus** | Can quantum-inspired optimisation help with multimodal route selection under changing traffic conditions? | Optimisation, QPSO, vehicle routing, SUMO, OpenStreetMap |
| **HARP-GPU** | Can recent workload history improve runtime prediction for GPU workloads under dynamic frequency scaling? | Machine learning, GPU computing, performance and energy awareness |
| **Computer-vision experiments** | How can vision and gesture input make desktop or interactive applications more natural to use? | OpenCV, MediaPipe, image processing and human-computer interaction |

Q-Transit Nexus is a research/prototype direction, not a production traffic platform. HARP-GPU is a research direction, not a claim of a published result. I prefer to make that distinction clear.

## Other work

I have also built smaller applications, course projects and experiments involving Python automation, desktop utilities, games, computer vision, gesture-controlled interfaces, and management tools.

They are part of the learning process, but I don't treat every experiment as a flagship project. The [portfolio](https://vaidikgandhi.vercel.app) is the better place to browse a wider selection of my work and see how my projects have evolved.

I also work on **[VaidikRatnam](https://vaidikratnam.com)**, a digital presence for my family's jewellery and gemstone business. It gives me a different kind of product problem: representing a real business, its expertise and its customer relationships with care.

## My toolbox

I choose technologies based on the problem. This is a snapshot of tools I've used across projects, not a claim that I use every item at the same level or in every codebase.

<p>
  <img src="https://skillicons.dev/icons?i=kotlin,python,java,ts,js,c,cpp&perline=7" alt="Languages: Kotlin, Python, Java, TypeScript, JavaScript, C and C++" />
</p>
<p>
  <img src="https://skillicons.dev/icons?i=androidstudio,react,nextjs,tailwind,fastapi,django,flask&perline=7" alt="Development tools and frameworks: Android Studio, React, Next.js, Tailwind, FastAPI, Django and Flask" />
</p>
<p>
  <img src="https://skillicons.dev/icons?i=sqlite,opencv,pytorch,tensorflow,git,github,vscode&perline=7" alt="Data, machine learning and developer tools" />
</p>

**Android:** Kotlin, Jetpack Compose, Room, MVVM, Coroutines, StateFlow, WorkManager and Gradle.

**Web and APIs:** React, Next.js, TypeScript, JavaScript, Tailwind CSS, FastAPI, Flask and Django.

**AI and computer vision:** OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow and PyTorch.

**Data and systems:** SQLite, SQL, local storage, SQLCipher, SUMO and OpenStreetMap / OSMnx workflows.

## How I approach engineering

- **Understand the workflow before choosing the stack.** The user problem should shape the product, not the other way around.
- **Treat constraints as real requirements.** Connectivity, privacy, battery, device capability and cost are often part of the normal operating environment.
- **Build a complete slice.** One dependable workflow is more valuable than a long list of half-working features.
- **Protect data and state.** Backups, interrupted writes, duplicate actions, migrations and recovery deserve deliberate attention.
- **Keep complexity earned.** Architecture should make the software easier to reason about and improve.
- **Learn from use and evidence.** A working prototype is a starting point; feedback and repeatable tests decide what needs to change.

## What I'm focusing on

- Improving the reliability, usability and real-world workflows of Girvi, JewelBill and AdvoKosh.
- Developing ResilTrace into a reproducible tool for testing Android failure and recovery behaviour.
- Exploring local peer-to-peer coordination and device-aware execution through NodeMeld.
- Learning more about distributed systems, applied optimisation, GPU performance and dependable software architecture.

## Education

**B.Tech — Computer Science & Engineering (Artificial Intelligence & Machine Learning)**  
LNCT, Bhopal, India

My coursework and independent learning have included programming, object-oriented development, databases, discrete mathematics and machine learning. I learn best by implementing what I study, finding where my understanding is incomplete, and improving the next version.

## Find me

<p>
  <a href="https://vaidikgandhi.vercel.app">Portfolio</a> ·
  <a href="https://vaidiktech.app">VaidikTech</a> ·
  <a href="https://vaidikratnam.com">VaidikRatnam</a> ·
  <a href="https://github.com/Vaidik04">GitHub</a> ·
  <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LinkedIn</a>
</p>

**Email:** [vaidik.gandhi1@gmail.com](mailto:vaidik.gandhi1@gmail.com)

---

<div align="center">
  <em>Still learning. Still building. Trying to make each release more useful, more reliable and a little less complicated.</em>
</div>
