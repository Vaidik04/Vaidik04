<table>
  <tr>
    <td valign="middle" width="72%">
      <p><sub>INDEPENDENT DEVELOPER · BHOPAL, INDIA</sub></p>
      <h1>Vaidik Gandhi</h1>
      <p><strong>I build practical software and explore the systems underneath it.</strong></p>
      <p>Android products, offline-first workflows, reliability engineering, peer-to-peer computing, and applied AI.</p>
      <p>
        <a href="https://vaidikgandhi.vercel.app">Portfolio</a> &nbsp;·&nbsp;
        <a href="https://vaidiktech.app">VaidikTech</a> &nbsp;·&nbsp;
        <a href="https://www.linkedin.com/in/vaidik-gandhi-395b11378">LinkedIn</a> &nbsp;·&nbsp;
        <a href="mailto:vaidik.gandhi1@gmail.com">Email</a>
      </p>
    </td>
    <td align="right" width="28%">
      <img src="./assets/profile/portrait.jpg" width="176" alt="Portrait of Vaidik Gandhi" />
    </td>
  </tr>
</table>

---

## A bit about me

I'm studying **Computer Science & Engineering (AI & ML) at LNCT, Bhopal**. Alongside college, I build and maintain software through **VaidikTech**, my independent product studio.

I enjoy working across the whole path: understanding a user's workflow, making the product, getting the details right, and then finding out what breaks when it meets real use. Most of my shipped work is Android-focused. My experiments tend to ask harder systems questions about reliability, devices working together, and using AI where it has a clear job.

I would rather show a working product or a well-explained engineering decision than fill a profile with skill percentages.

## Products

The products below are built around specific professions. Their day-to-day workflows are different, and the software should respect that.

<table>
  <tr>
    <td align="center" valign="top" width="33%">
      <img src="./assets/products/girvi-icon.png" width="58" alt="Girvi app icon" />
      <h3>Girvi</h3>
      <p><sub>PLEDGE &amp; GIRVI BUSINESS</sub></p>
      <img src="./assets/products/girvi-dashboard.png" width="132" alt="Girvi application dashboard" />
      <p align="left">An offline-first ledger for customer, pledged-item, loan, interest, renewal, and payment records.</p>
      <p><a href="https://play.google.com/store/apps/details?id=com.girvi.app">Google Play ↗</a></p>
    </td>
    <td align="center" valign="top" width="33%">
      <img src="./assets/products/jewelbill-icon.png" width="58" alt="JewelBill app icon" />
      <h3>JewelBill</h3>
      <p><sub>JEWELLERY RETAIL</sub></p>
      <img src="./assets/products/jewelbill-dashboard.png" width="132" alt="JewelBill application dashboard" />
      <p align="left">Billing and shop workflows for jewellers: GST invoices, metal-weight calculations, old-gold exchange, inventory, and workshop operations.</p>
      <p><a href="https://vaidiktech.app">Product details ↗</a></p>
    </td>
    <td align="center" valign="top" width="33%">
      <img src="./assets/products/advokosh-icon.png" width="58" alt="AdvoKosh app icon" />
      <h3>AdvoKosh</h3>
      <p><sub>LEGAL PRACTICE</sub></p>
      <img src="./assets/products/advokosh-dashboard.png" width="132" alt="AdvoKosh application dashboard" />
      <p align="left">Practice organisation for advocates: matters, clients, court diary, hearing schedules, fees, notices, and documents.</p>
      <p><a href="https://vaidiktech.app">Product details ↗</a></p>
    </td>
  </tr>
</table>

More about the products: **[vaidiktech.app](https://vaidiktech.app)**.

## Engineering work

These are the projects where I spend time on the underlying system design, not just the interface.

### [NodeMeld](https://github.com/Vaidik04/NodeMeld) · Peer-to-peer Android computing

Can nearby Android phones share useful work without sending every task to a cloud backend?

NodeMeld explores that question with a coordinator/worker model and document OCR as an initial workload. The project covers peer discovery and pairing, task leases and retries, result verification, local execution, and scheduling that considers device constraints such as battery and thermal state.

**Built with:** Kotlin, Jetpack Compose, Room, Google Nearby Connections, ML Kit.

### [ResilTrace](https://github.com/Vaidik04/ResilTrace) · Android reliability testing

An app showing “Saved” is not proof that the data survived a network drop, process death, or a restart.

ResilTrace is a local-first testing framework for defining failure scenarios, injecting network/lifecycle/power/permission conditions, checking application state through probes, and collecting reproducible evidence. It distinguishes a genuine failure from a test that could not reach a reliable conclusion.

**Built with:** Python, YAML scenarios, ADB, Android instrumentation, and a Kotlin probe SDK.

<div align="center">
  <img src="./assets/diagrams/engineering-systems.svg" width="100%" alt="Simplified execution flows for ResilTrace and NodeMeld" />
</div>

### [AI Disaster Response](https://github.com/Vaidik04/AIDisasterSOS_app)

An earlier applied-AI prototype exploring SOS communication, rescue workflows, voice input, and computer-vision-assisted situational awareness.

## Research & experiments

These are active areas of exploration, not claims of finished products or proven research results.

- **Q-Transit Nexus** — quantum-inspired traffic and route optimisation, exploring QPSO-style methods, vehicle-routing problems, SUMO, and OpenStreetMap-based networks.
- **HARP-GPU** — *History-Aware Runtime Prediction for GPU Workloads*: investigating whether recent workload history can help predict runtime under dynamic GPU frequency scaling.
- **Computer vision** — smaller experiments with OpenCV, MediaPipe, ML Kit, object detection, and gesture-based interaction.

## Tools I reach for

**Languages:** Kotlin, Python, Java, TypeScript, JavaScript, SQL, C/C++  
**Android:** Jetpack Compose, Room, Coroutines, StateFlow, WorkManager, Gradle  
**Web & backend:** React, Next.js, HTML/CSS, Tailwind CSS, FastAPI, Flask, Django  
**AI & vision:** OpenCV, MediaPipe, ML Kit, YOLO, scikit-learn, TensorFlow, PyTorch  
**Data & systems:** SQLite, SQLCipher, Git, Android SDK, SUMO, OpenStreetMap / OSMnx

I use different parts of this stack at different depths. The repository for each project is the best place to see the actual implementation.

## A few things I care about when building

- **The workflow comes first.** Understand what people need to do before deciding what the application should look like.
- **Offline is a real requirement.** Connectivity, privacy, and device limits are product constraints, not edge cases.
- **Correctness is part of UX.** A clean screen means little if calculations, records, backups, or recovery are unreliable.
- **Finish a useful slice.** A small end-to-end feature teaches more than a long list of half-built features.
- **Keep learning in public.** Document the decisions, test the assumptions, and improve the next version.

## Outside the code

**[VaidikRatnam](https://vaidikratnam.com)** — a digital presence for my family's jewellery and gemstone business. It gives me another perspective on building for a real business, where trust and domain knowledge matter as much as the interface.

**[My portfolio](https://vaidikgandhi.vercel.app)** — a broader view of selected projects and experiments.

---

<p align="center">
  <sub>Thanks for stopping by. I'm always interested in thoughtful conversations about Android, product engineering, reliable systems, and applied AI.</sub>
</p>
