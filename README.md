<p align="center">
  <a href="https://ziad-khaled-ai.github.io/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
      <img alt="Ziad Khaled — Veriales Research · AI Researcher &amp; Systems Engineer" src="./assets/hero-dark.svg" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://ziad-khaled-ai.github.io/"><strong>SYNAPSE Portfolio</strong></a> &nbsp;·&nbsp;
  <a href="https://ziad-khaled-ai.github.io/atlas/"><strong>ATLAS 3D City</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/veriales-research"><strong>Veriales Research</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/ziad-khaled-ai/null-semantics"><strong>null-semantics</strong></a> &nbsp;·&nbsp;
  <a href="#engineered-systems">Systems</a> &nbsp;·&nbsp;
  <a href="#technical-stack">Stack</a> &nbsp;·&nbsp;
  <a href="#education-and-credentials">Credentials</a>
</p>

I’m **Ziad Khaled**, founder of [Veriales Research](https://github.com/veriales-research) and Data Science undergraduate at Helwan National University. I build **verifiable AI & compiler systems** that test whether rewrites preserve semantics, alongside **Arabic NLP retrieval pipelines** and **interactive 3D digital twins**.

<p align="center">
  <a href="https://ziad-khaled-ai.github.io/#lab">
    <img src="./assets/synapse-card.jpg" width="49%" alt="SYNAPSE — Try the interactive research lab" />
  </a>
  <a href="https://ziad-khaled-ai.github.io/atlas/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/atlas-dark.jpg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/atlas-light.jpg" />
      <img src="./assets/atlas-dark.jpg" width="49%" alt="ATLAS — Explore the 3D project city" />
    </picture>
  </a>
</p>

---

## Flagship Research · SparkWeave-Arabic

<a href="https://ziad-khaled-ai.github.io/#lab">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/sparkweave-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/sparkweave-light.svg" />
    <img alt="SparkWeave-Arabic Wave 3: 58/59 Spark 4.2 matches and 3VL counterexample" src="./assets/sparkweave-dark.svg" width="100%" />
  </picture>
</a>

**When does a missing value become a word?** SparkWeave-Arabic compiles a restricted subset of Python Arabic text-normalization UDFs into native Spark SQL and differentially verifies both implementations. On live Apache Spark 4.2, the strict grammar compiler matched Python on **58 of 59 single-column cases** — catching a three-valued logic divergence where Python f-strings coerce `None` into `"None"` while Spark SQL propagates `NULL`.

[**Run the Python + SQLite counterexample →**](https://github.com/ziad-khaled-ai/null-semantics) &nbsp;·&nbsp; [**Explore the interactive 59-cell benchmark →**](https://ziad-khaled-ai.github.io/#work) &nbsp;·&nbsp; [**Visit the Data Center in ATLAS →**](https://ziad-khaled-ai.github.io/?atlas=sparkweave)

<details>
<summary>Compiler architecture, verification workflow &amp; measured results</summary>

```mermaid
flowchart LR
    UDF["Python Arabic UDF"] --> GATE["AST Static Gate"]
    GATE -->|"Unsupported"| REJ["Safe Rejection"]
    GATE -->|"Supported"| TRANS["Deterministic + LLM Translator"]
    TRANS --> VER["Differential Verifier (CEGIS + Z3 SMT + 3VL)"]
    VER -->|"Counterexample"| TRANS
    VER --> MUT["Mutation Audit (158 Mutants)"]
    MUT --> SQL["Native Spark 4.2 SQL"]
```

1. Parse the Python AST and statically reject constructs outside the expressible grammar.
2. Synthesize native Catalyst SQL and test equivalence against Python across profiled and adversarial inputs (tashkeel, hamza variants, teh marbuta, tatweel, and missing values).
3. Feed any disagreement back as a regression counterexample and re-verify the repaired expression.

| Dimension | Verified result |
| --- | --- |
| **Arabic UDF dev corpus & AST gate** | `94` UDFs across 6 epochs (`0/94` few-shot overlap) · Wave 3 AST gate `61/94` (`64.9%`; pre-Wave-3 `54/94` = `57.4%`) |
| **Wave 3 grammar compiler** | `58/59` (`98.3%`) on Spark 4.2 single-column text domain; `53/53` (`100.0%`) pre-Wave-3 |
| **Proof-carrying mutation audit** | `158/158` resolved (`121` refuted + `37` conditional-equivalent under abstraction, `46/46` SMT-LIB re-checked; live H2-on-Spark diagnostic rejected `31/182` historical non-strict pairs incl. `10/37` SMT pairs) |
| **Runtime, suite & manifest** | Up to `20.4×` single-node speedup (`10K` rows, synthetic single-column, `0` mismatches) · `1,546` collected pytest tests (`1,537` passed, `9` skipped full Spark; `129/129` Spark-marked) · `469`-entry SHA-256 manifest (`M001–M791`) |

*Scope note:* These results are empirical, adversarially probed, and bounded to the evaluated artifacts. Symbolic checks apply only within their stated assumptions, and an inconclusive (`unknown`) check remains inconclusive.

</details>

---

## Engineered Systems

<a href="https://ziad-khaled-ai.github.io/?atlas=city">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/systems-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/systems-light.svg" />
    <img alt="Architectural blueprint index of eight engineered systems" src="./assets/systems-dark.svg" width="100%" />
  </picture>
</a>

Open any system to read its engineering case study in **SYNAPSE** or step inside its interactive 3D building in **ATLAS**. Research and academic source repositories remain private during manuscript and capstone evaluation; walkthroughs are available on request.

| System | Domain | Core Architecture | Explore |
| --- | --- | --- | --- |
| **SparkWeave-Arabic** | Big Data & Verification | Python-to-Spark 4.2 SQL compiler · AST gate (`61/94`) · CEGIS + Z3 SMT · `158`-mutant audit · `1,546` tests | [Research](https://ziad-khaled-ai.github.io/#work) · [3D](https://ziad-khaled-ai.github.io/?atlas=sparkweave) |
| **null-semantics** | Public Counterexample | Minimal offline Python + SQLite counterexample of `NULL` vs. stringified `"None"` in SQL rewrites | [Repository](https://github.com/ziad-khaled-ai/null-semantics) |
| **Smart Classroom Twin** | IoT · 3D · Security | ESP32 RFID + ONNX face anti-spoofing · LittleFS offline sync · SHAP risk analytics · Three.js twin | [Case](https://ziad-khaled-ai.github.io/#case/classroom) · [3D](https://ziad-khaled-ai.github.io/?atlas=classroom) |
| **Dual-Role TreeSHAP MARL** | Explainable RL | Exact online `TreeSHAP` inside `JointFSDAEnv` coupling feature selection (`π_FS`) & minority synthesis (`π_DA`) | [Research](https://ziad-khaled-ai.github.io/#tree-shap) · [3D](https://ziad-khaled-ai.github.io/?atlas=simulation) |
| **MIZAN Legal Assistant** | Arabic NLP · RAG | AraBERT 7-domain router · BiLSTM chunking · FAISS + BM25 RRF · `0.24` BGE-M3 refusal gate · SILMA-9B | [Case](https://ziad-khaled-ai.github.io/#case/mizan) · [3D](https://ziad-khaled-ai.github.io/?atlas=mizan) |
| **BYD EV Service Center** | Interactive 3D Web | Procedural Three.js / R3F sedan · Bilingual RTL/EN booking lookup · Express + SQLite + JWT workshop portal | [Case](https://ziad-khaled-ai.github.io/#case/byd) · [3D](https://ziad-khaled-ai.github.io/?atlas=byd) |
| **Music Streaming Ontology** | Semantic Web · KG | Formal W3C OWL 2 DL schema (`21` classes, `61` individuals) · HermiT `0` violations · SPARQL 1.1 & VOWL 2 | [Case](https://ziad-khaled-ai.github.io/#case/ontology) · [3D](https://ziad-khaled-ai.github.io/?atlas=ontology) |
| **Prova v4** | Experimentation · Ledger | Zero-dep Python + TypeScript · Sequential stats · `200`-vector HMAC assignment parity · SHA-256 Merkle chain · Postgres RLS DDL + SQLite runtime (`70` tests) | [Case](https://ziad-khaled-ai.github.io/#case/prova) · [3D](https://ziad-khaled-ai.github.io/?atlas=prova) |

<details>
<summary>System architecture diagrams (Classroom Twin, MARL TreeSHAP, MIZAN RAG) &amp; additional builds</summary>

### Smart Classroom 3D Digital Twin Flow

```mermaid
sequenceDiagram
    autonumber
    participant ESP as ESP32 Gate Node
    participant VIS as ONNX Vision Worker
    participant API as Flask API (HMAC + AES-256-GCM)
    participant DB as MySQL 8.0 (3NF)
    participant ML as SHAP At-Risk ML
    participant UI as React + Three.js Twin

    ESP->>API: Signed RFID tap (HMAC-SHA256 + persistent nonce)
    API->>VIS: Face verification + passive/blink anti-spoof
    VIS-->>API: Verified identity + liveness score
    API->>DB: Commit attendance + audit trail
    DB->>ML: Evaluate student risk + SHAP drivers
    ML-->>API: Early advisor alert
    API-->>ESP: Signed unlock + display acknowledgment
    API-->>UI: Socket.IO telemetry & 3D scene update
```

### Dual-Role Online TreeSHAP in Cooperative MARL

```mermaid
flowchart TB
    DATA["Stratified Splits (60 / 20 / 20)"] --> ENV["JointFSDAEnv (PettingZoo ParallelEnv)"]
    ENV --> CLF["Tree Ensemble (LightGBM / XGBoost)"]
    CLF --> GLOBAL["TreeSHAPImportanceProvider (stratified <= 512)"]
    CLF --> LOCAL["LocalMisclassifiedSHAPExtractor (minority-priority <= 256)"]
    GLOBAL --> ALIGN["Subspace-to-Full Alignment + row_id"]
    LOCAL --> ALIGN
    ALIGN -->|"Global mean abs SHAP"| FS["Agent 1: Feature Selection"]
    ALIGN -->|"Signed local error SHAP"| DA["Agent 2: Adaptive Augmentation"]
    FS --> ENV
    DA --> ENV
```

### MIZAN Egyptian Arabic Legal RAG Pipeline

```mermaid
stateDiagram-v2
    [*] --> Normalize : Arabic query
    Normalize --> Classify : clean_arabic_text
    Classify --> Route : AraBERT 7-domain classifier
    Route --> Retrieve : BiLSTM complexity (4 vs 10 chunks)
    Retrieve --> Rerank : FAISS (Qwen3) + BM25 via RRF
    Rerank --> Gate : BGE-M3 cross-encoder score
    Gate --> Generate : Score at least 0.24
    Gate --> Refuse : Score below 0.24
    Generate --> [*] : SILMA-9B 4-bit grounded answer
    Refuse --> [*] : Controlled safe refusal
```

### Additional Software & Edge AI Studies

- **[ERP Equipment Management Platform](https://ziad-khaled-ai.github.io/#case/erp)** — Full-stack TypeScript + Python platform tracking equipment registration, assignment transitions, and maintenance states.
- **[Bug Tracking System & Edge AI Study](https://ziad-khaled-ai.github.io/#case/edge)** — Multi-role Java Swing OOP issue tracker (`COM 210`) alongside a spatial study on post-training quantization, pruning, and distillation for edge latency budgets.

</details>

---

## Technical Stack

| Domain | Core Technologies |
| --- | --- |
| **Big Data & Verification** | `Apache Spark 4.2` · `PySpark` · `Catalyst SQL` · `Hadoop` · `PyArrow` · `AST / BNF Compilation` · `CEGIS` · `Z3 SMT` · `Mutation Testing` |
| **AI, Explainable ML & RL** | `PyTorch` · `TreeSHAP` · `Multi-Agent RL (CTDE)` · `PettingZoo` · `LightGBM` · `XGBoost` · `scikit-learn` · `SMOTE / ADASYN` · `ONNX` |
| **Arabic NLP & Retrieval** | `Arabic Normalization` · `AraBERT` · `BiLSTM` · `Qwen3-Embedding` · `BGE-M3` · `SILMA-9B (4-bit)` · `FAISS` · `BM25` · `RRF` |
| **Knowledge Graphs & Data** | `OWL 2 DL` · `RDF/XML` · `Protégé` · `HermiT` · `SPARQL 1.1` · `PostgreSQL (FORCE RLS)` · `MySQL 8.0 (3NF)` · `SQLite` |
| **Full-Stack, 3D & Edge** | `Python` · `TypeScript` · `JavaScript` · `Java` · `C++` · `React` · `Three.js` · `Flask` · `FastAPI` · `Express` · `ESP32 FreeRTOS` · `Docker` |

<details>
<summary>Expanded languages, verification tooling &amp; security practices</summary>

- **Languages:** `Python`, `SQL`, `TypeScript`, `JavaScript`, `Java`, `C++`, `SPARQL 1.1`, `LaTeX`
- **Verification & Testing:** `Pytest`, `Hypothesis`, `Differential Testing`, `SMT-LIB`, `SHA-256 Evidence Manifests`, `GitHub Actions`
- **Security & Backend:** `AES-256-GCM`, `HMAC-SHA256`, `JWT`, `bcrypt`, `Socket.IO`, `Raw WebSockets`, `Fail-Closed Configuration`
- **Spoken Languages:** Arabic (Native) · English (Professional)

</details>

---

## Education and Credentials

Based in **Los Angeles, CA, USA**

**Helwan National University (HNU)** — **B.Sc. in Data Science**, Faculty of Computers & Information Technology *(2023 – 2027)*

Senior focus in Big Data Engineering (`Hadoop` & `Apache Spark`), Reinforcement Learning, Knowledgebase Management Systems (`OWL 2 DL` / `SPARQL`), Data Wrangling, Information Modeling, Deep Learning, Data Visualization, and Cross-Track Graduation Capstone (`COM 400` / `COM 498`).

<a href="https://ziad-khaled-ai.github.io/#credentials">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/credentials-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/credentials-light.svg" />
    <img alt="DataCamp record: 3 certifications, 2 tracks, 18 guided projects, and 20 courses" src="./assets/credentials-dark.svg" width="100%" />
  </picture>
</a>

| DataCamp Professional Certification | Awarded |
| --- | --- |
| **AI Engineer for Data Scientists Associate** | December 15, 2026 |
| **Associate Data Engineer** | December 15, 2026 |
| **Python Developer Associate** | December 20, 2026 |

**Skill Tracks:** Deep Learning in Python (18h) · Image Processing in Python (12h) · [**Browse all 40 courses, projects & tracks →**](https://ziad-khaled-ai.github.io/#learning)

<details>
<summary>Selected guided projects &amp; coursework</summary>

| Focus | Guided Project | Related Course |
| --- | --- | --- |
| Computer Vision | Classifying X-Ray Images using PyTorch | Deep Learning for Images with PyTorch |
| Reinforcement Learning | Taxi Route Optimization with Reinforcement Learning | Reinforcement Learning with Gymnasium in Python |
| Data Visualization | Visualizing the History of Nobel Prize Winners | Understanding Data Visualization |
| NLP & Transformers | Service Desk Ticket Classification with Deep Learning | Transformer Models with PyTorch |

</details>

---

## Research Collaboration

Open to collaborating on **counterexample-guided verification**, **verifiable reward design (RLVR)**, and **rigorous evaluation for Arabic NLP**.

[**Veriales Research**](https://github.com/veriales-research) &nbsp;·&nbsp; [**SYNAPSE Portfolio**](https://ziad-khaled-ai.github.io/) &nbsp;·&nbsp; [**ATLAS 3D City**](https://ziad-khaled-ai.github.io/atlas/) &nbsp;·&nbsp; [**Public Repositories**](https://github.com/ziad-khaled-ai?tab=repositories)

---

## Contribution Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ziad-khaled-ai/ziad-khaled-ai/output/snake.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ziad-khaled-ai/ziad-khaled-ai/output/snake-light.svg" />
  <img alt="Contribution snake animation" src="https://raw.githubusercontent.com/ziad-khaled-ai/ziad-khaled-ai/output/snake.svg" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ziad-khaled-ai/ziad-khaled-ai/output-3d/profile-night-rainbow.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ziad-khaled-ai/ziad-khaled-ai/output-3d/profile-green-animate.svg" />
  <img alt="3D contribution graph" src="https://raw.githubusercontent.com/ziad-khaled-ai/ziad-khaled-ai/output-3d/profile-night-rainbow.svg" width="100%" />
</picture>

<details>
<summary>Recent public activity (auto-updated)</summary>

<!--START_SECTION:activity-->

- 2026-12-31 &middot; Updated [ziad-khaled-ai.github.io](https://github.com/ziad-khaled-ai/ziad-khaled-ai.github.io)
- 2026-12-31 &middot; Updated [null-semantics](https://github.com/ziad-khaled-ai/null-semantics)

<!--END_SECTION:activity-->

</details>

<details>
<summary>Public repository index (auto-updated)</summary>

<!--START_SECTION:repos-->

| Repository | Last push (UTC) |
| --- | --- |
| [ziad-khaled-ai](https://github.com/ziad-khaled-ai/ziad-khaled-ai) | 2027-01-02 |
| [ziad-khaled-ai.github.io](https://github.com/ziad-khaled-ai/ziad-khaled-ai.github.io) | 2026-12-31 |
| [null-semantics](https://github.com/ziad-khaled-ai/null-semantics) | 2026-12-31 |

<!--END_SECTION:repos-->

</details>

---

<sub>© 2026 Ziad Khaled · Veriales Research · Licensed under [MIT](LICENSE)</sub>
