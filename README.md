<div align="center">
Vaidik Gandhi
Software Developer · Product Builder · Computer Science (AI & ML)
I build software for real workflows — from offline-first Android products to tools that explore reliability, peer-to-peer computing, and applied AI.
<p>
  <a href="https://vaidikgandhi.vercel.app">Portfolio</a> ·
  <a href="https://vaidiktech.app">VaidikTech</a> ·
  <a href="https://github.com/Vaidik04">GitHub</a> ·
  <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LinkedIn</a>
</p>
</div>

Hello, I'm Vaidik
I'm a B.Tech student in Computer Science & Engineering (Artificial Intelligence & Machine Learning) at LNCT, Bhopal, India. I work across native Android development, Python, web technologies, and applied machine learning. Alongside college, I'm building VaidikTech, an independent software brand through which I develop and publish practical products.
I didn't get into software just to collect frameworks. I'm interested in the entire path from a real problem to a tool someone can depend on: understanding the workflow, choosing a sensible architecture, building the product, and finding out what happens when it meets real-world constraints.
Some of my projects start with everyday business needs — keeping a pledge ledger, preparing a jewellery invoice, or organising a legal practice. Others start with engineering questions: Can nearby phones divide work without a cloud service? Can an Android app be tested for recovery instead of only being judged on its happy path? How should a system make decisions when the network, battery, or device itself is unreliable?
Those questions shape most of what I build.
What I work on
Android and local-first software — native Kotlin, Jetpack Compose, Room, application architecture, device capabilities, and data that remains useful without a constant connection.
Product engineering — turning specific user workflows into focused applications, with attention to usability, data integrity, privacy, and maintainability.
Reliability and distributed systems — failure recovery, task coordination, peer-to-peer communication, scheduling, and reproducible testing.
Applied AI and computer vision — using machine learning and vision techniques where they solve a defined problem.
Algorithms and optimisation — exploring routing, scheduling, simulation, and workload-aware performance.

Products I'm building through VaidikTech
I like building for users whose work is often overlooked by generic software. These products are shaped around specific workflows rather than trying to become everything for everyone.
Product	What it is	Availability
Girvi	An offline-first Android ledger for pawn, pledge, and girvi businesses. It supports customer and item records, interest calculations, renewals, top-ups, partial payments, transaction history, overdue reminders, and encrypted backup and restore.	Google Play
JewelBill	A jewellery billing and shop-management app for retailers and goldsmiths. Its workflows cover GST invoices and estimates, metal-weight calculations, old-gold exchange, customer dues, PDF and WhatsApp sharing, and Bluetooth thermal printing, with inventory, HUID-tag, karigar, repair-job, and daybook workflows.	Google Play
AdvoKosh	An offline-first practice-management app for Indian advocates. It brings together matters, client intake, court diary and hearing schedules, legal notices, fee and client ledgers, statutory tools, and an encrypted document vault.	Google Play
The idea behind VaidikTech: software should fit the way a person actually works. A shop owner should not need to learn an oversized enterprise system to issue a bill. A professional should not have to trade control of sensitive records for a convenient interface. I try to start with the workflow and let that guide the technology.
Visit vaidiktech.app for the product portfolio.
Engineering projects
These projects represent the parts of engineering I keep coming back to: resilience, distributed work, local execution, and systems that behave predictably under constraints.
ResilTrace
A local-first reliability testing and recovery verification framework for Android.
A test that taps Save and sees a success message does not necessarily prove that the data survived. ResilTrace is designed to test the harder part: what happens when the connection drops, the process is killed, the app enters Doze, or a permission changes — and whether the application can recover without losing or duplicating work.
The project brings together:
A Python CLI and declarative YAML test scenarios.
Fault labs for network, lifecycle, power, and permission conditions.
Android instrumentation and system-level probes for checking state beyond the UI.
Reproducible run evidence, timelines, screenshots, and reports.
Explicit outcomes such as `PASS`, `FAIL`, `INCONCLUSIVE`, and `UNSUPPORTED` rather than treating missing evidence as success.
What I'm learning: reliable test orchestration, Android internals, fault injection, observability, and the difference between a screen that appears correct and state that is actually correct.
NodeMeld
Peer-to-peer task execution and document OCR across nearby Android devices.
NodeMeld explores how a group of nearby phones can coordinate work without depending on a remote server. One device can coordinate tasks while other devices contribute local processing capacity. The project uses Android peer discovery and local communication, with on-device OCR as a concrete workload.
Areas explored include:
Nearby device discovery, pairing, and peer-to-peer communication.
Task state, leases, retries, and result verification.
On-device text recognition and image preprocessing.
Scheduling that considers practical device constraints such as battery and thermal state.
DAG-based workflows and a discrete-event simulation / experimentation layer.
What I'm learning: distributed task execution, mobile networking, fault tolerance, local cryptography, and the trade-offs involved in using phones as a small cooperative compute environment.
AI Disaster Response
An earlier applied-AI and emergency-response project exploring SOS communication, rescue workflows, voice input, and computer-vision-assisted situational awareness. It helped me work through the challenges of combining mobile interfaces, backend services, and machine-learning components in a time-sensitive use case.

Research and experiments
Not everything I explore is a released product. I keep a separate space for technical questions that need modelling, simulation, or more investigation before they become something people can use.
Q-Transit Nexus — quantum-inspired traffic and route optimisation. An intelligent multimodal routing research/prototype direction involving vehicle-routing concepts, QPSO-style optimisation, and traffic simulation with tools such as SUMO and OpenStreetMap-based data workflows. The goal is to investigate how route decisions can adapt to changing traffic conditions; it is an exploration, not a claim of a production traffic platform.
HARP-GPU — History-Aware Runtime Prediction for GPU Workloads. A research direction focused on whether recent workload history can help predict GPU performance under dynamic frequency scaling. It connects machine learning, GPU computing, runtime prediction, and energy-aware systems.
Computer vision and interaction experiments. Smaller builds involving OpenCV, MediaPipe, gesture and virtual-input interfaces, image processing, and interactive applications.
I value these experiments because they force me to understand a problem more deeply before deciding whether it deserves a product.
Beyond software products
VaidikRatnam
A digital presence for my family's jewellery and gemstone business, bringing together jewellery, gemstone guidance, and astrology-related services. Working on it gives me a different perspective from building standalone apps: the product has to represent a real business, its people, its expertise, and the trust involved in helping customers make considered decisions.
My portfolio
My portfolio brings together selected projects, experiments, and the engineering ideas behind them. It is the best place to get a broader view of what I've built beyond the projects highlighted here.

Technology I use
I choose a stack based on the job. This is a snapshot of tools I've worked with across projects and experiments — not a claim that every technology below is used in production or that I have the same depth in all of them.
Area	Technologies
Languages	Kotlin, Python, Java, TypeScript, JavaScript, SQL; some C and C++
Android	Android SDK, Jetpack Compose, Room, MVVM, Coroutines, StateFlow, WorkManager, Gradle
Web	React, Next.js, HTML, CSS, Tailwind CSS
Backend and APIs	FastAPI, Flask, Django, REST APIs
AI and computer vision	OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow, PyTorch
Data and storage	SQLite, Room, SQLCipher, relational databases, local file storage
Developer tools	Git, GitHub, Android Studio, VS Code, Gradle
Simulation and optimisation	SUMO, OpenStreetMap / OSMnx workflows, numerical and optimisation libraries

How I approach building
Start with the user and the workflow. Understand what someone is trying to accomplish before deciding what the application should look like.
Treat constraints as part of the design. Connectivity, privacy, device performance, cost, and existing habits are not edge cases if users face them every day.
Build a complete slice first. A small workflow that works end to end is more useful than a long feature list that only works in a demo.
Test what can go wrong. Think about interrupted writes, duplicate actions, lost connectivity, process death, invalid input, backups, and recovery.
Keep the architecture understandable. Complexity is sometimes necessary, but it should earn its place and make the product easier to evolve.
Improve from evidence. Feedback, actual use, and repeatable tests should influence what gets built next.
What I'm focused on
Making ResilTrace a more useful and reproducible way to test Android failure and recovery behaviour.
Taking NodeMeld further as an experiment in local peer-to-peer coordination and device-aware execution.
Improving the real-world workflows and overall product quality of Girvi, JewelBill, and AdvoKosh.
Learning more about distributed systems, applied optimisation, GPU performance, and dependable software architecture.
Education
B.Tech — Computer Science & Engineering (Artificial Intelligence & Machine Learning)  
LNCT, Bhopal, India.
My learning also includes coursework and independent study in programming, object-oriented development, databases, discrete mathematics, and machine learning. I learn best by turning concepts into working projects and then examining where the first version falls short.

Let's connect
I'm interested in conversations with developers, founders, researchers, and people working on practical technology — especially Android, local-first software, applied AI, distributed systems, and product engineering.
Portfolio: vaidikgandhi.vercel.app
VaidikTech: vaidiktech.app
GitHub: @Vaidik04
LinkedIn: Vaidik Gandhi
Email: vaidik.gandhi1@gmail.com

<div align="center">
Still learning. Still building. Always trying to make the next version more useful, more reliable, and easier to understand.
</div>
