<h1 align="center">Shreyas Agarwal</h1>

<p align="center">
  Data &amp; systems engineer<br>
  I build software around real construction problems, and I study how networks hold together and fail.
</p>

<p align="center">
  <a href="https://agarwal.systems"><img src="https://img.shields.io/badge/agarwal.systems-24292f?style=flat-square" alt="agarwal.systems" /></a>
  <a href="https://transit.agarwal.systems"><img src="https://img.shields.io/badge/Transit_Intelligence-live-0b7a75?style=flat-square" alt="Transit Intelligence, live" /></a>
  <a href="https://linkedin.com/in/shreyasagarwal01"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
</p>

I came to software from computational ecology at ETH Zürich, where I modelled how plant–insect networks collapse when species disappear. The question has stayed the same: what happens when a part goes missing? At work I ask it of construction data systems. In my own time I ask it of transport networks and ecosystems.

### By the numbers

| | |
| ---: | --- |
| **30 s → 3–5 s** | Dashboard load, after moving the analytics engine into the browser tab |
| **3 GB → 60 MB** | Data behind a developer's BI, on-prem, after the pipeline rebuild: hours to seconds |
| **0 dependencies** | in the Go gateway that routes every etiS request to the right enterprise's servers |
| **208,410 queries in 28 s** | Every Swiss station, six departures each, through my Rust routing engine |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg">
  <img src="assets/activity-light.svg" width="800" alt="My contributions over the last 52 weeks, by week, public and private">
</picture>

<!-- ACTIVITY:START -->
<sub>Last 52 weeks: 2,893 commits and private contributions · 119 pull requests · 0 reviews · longest streak 13 days · updated 02 Jan 2027</sub>
<!-- ACTIVITY:END -->

---

## Construction technology

At 5D VDC I lead engineering for **etiS**, a product suite for construction and infrastructure data. The work starts on site, with a quantity surveyor, a planner or a billing team. It then becomes a data model and an architecture, and finally software they use every day. Most of it is private, so here is what each part solves.

| Problem on site | What I led |
| --- | --- |
| **How much material is in this design?** | **Quant**, BIM quantity takeoff computed in the browser against model data synced from Autodesk Construction Cloud. Published takeoffs become immutable versions. |
| **Is the work on site keeping to plan?** | **Track**, plan-vs-actual across several models, with 4D playback and running-account bills tied to measured progress. |
| **Large models are slow to open.** | **etis-viewer**: IFC models are baked once on the server into geometry the browser streams, so it never parses raw IFC in production. |
| **Analytics on site data are slow, and dashboards take minutes.** | **Edge Engine**, a client-side query layer over DuckDB-WASM and OPFS. Filtering and aggregation run in the browser tab. |
| **A developer's BI has to run on its own Windows machines.** | An on-prem ETL engine (Python, SQLMesh, DuckDB) with a .NET supervisor, a WPF desktop app and an installer. It survives crashes without re-downloading. |
| **Enterprise clients each run their own servers, and their networks keep changing.** | **edge-ec2**, a Go reverse proxy in front of every product. It routes each request to the right enterprise's own server, so a new client or a changed VPC is a config reload. |
| **Five products drifting apart.** | Shared foundations: one backend platform library, one UI library, one dependency catalog for the whole suite, and the AWS accounts defined in OpenTofu. |

<!-- Optional image: plan-vs-actual viewer or a Quant takeoff screen, with client data removed. Save as assets/etis-plan-vs-actual.png -->

I was credited on the core implementation team for DLF's move to Autodesk Construction Cloud, presented at Autodesk University 2025.

---

## Network science and geospatial intelligence

### [Transit Intelligence](https://github.com/Shreyas-Agarwal/transit-intelligence) · [live](https://transit.agarwal.systems)

All 34,735 stations in Switzerland and every scheduled trip, modelled as a time-dependent graph. A Rust routing engine works out how many places each station reaches within 30, 60 and 90 minutes, at 18 times of day and week, and maps the result onto H3 hexagons across the country.

<p align="center">
  <img src="assets/transit-hex-national.png" width="49%" alt="Switzerland on H3 hexagons, coloured by the number of places reachable within 60 minutes by public transport at weekday noon" />
  <img src="assets/transit-hex-change.png" width="49%" alt="Switzerland on H3 hexagons, coloured by the change in places reachable within 60 minutes between weekday 06:00 and 23:00" /><br>
  <sub><b>Left:</b> places reachable within 60 minutes at weekday noon; darker blue is more. <b>Right:</b> 23:00 against 06:00; darker orange is more reach lost, blue is reach gained. Hexagons are 5 km².</sub>
</p>

- **At 23:00 the network shrinks to a fraction of itself.** 40% of the stations that have service at noon can reach fewer than 10 places within an hour.
- **Reach is very unequal.** The median station in canton Zürich reaches 678 places within an hour; in Obwalden it reaches 17.
- **Delays grow faster than they start.** In Zürich, a tram held ten times longer passes on more than 300 times the lateness.

<p align="center">
  <a href="https://transit.agarwal.systems/delays"><img src="assets/delay-cascade.gif" width="480" alt="Animated map of Zurich: one tram held for 8 minutes at Paradeplatz, and the delay spreading to 17 other trips" /></a><br>
  <sub>Hold one tram at Paradeplatz for 8 minutes, and 17 other trips run late. <a href="https://transit.agarwal.systems/delays">Try your own</a></sub>
</p>

Every earliest arrival the engine finds matches an independent search. Built with Rust, Python, Polars, FastAPI, SvelteKit, MapLibre and DuckDB-WASM, with 24 ADRs, one for every decision that would be expensive to undo.

### trophiCH (in progress)

The insect–plant layer of the Swiss national trophic metaweb (about 24,000 species), rebuilt as local networks for each river catchment from GBIF records, to compare how herbivory, pollination and parasitism covary with elevation and catchment size. The data is unpublished, so the repository stays private for now.

### Earlier

- **Master's research, ETH Zürich:** cascading extinctions in plant–insect networks, and which losses push them past a tipping point.
- [**go-event-lab**](https://github.com/Shreyas-Agarwal/go-event-lab): concurrency and event-processing benchmarks in Go.
- [**lakehouse-engineering-lab**](https://github.com/Shreyas-Agarwal/lakehouse-engineering-lab): one system implemented from Pandas through to Spark.

---

## Open source

### [react-native-duckdb](https://github.com/Shreyas-Agarwal/react-native-duckdb) (in progress)

Analytical SQL inside a mobile app: DuckDB running on the phone, without a server. This is my fork of [Pranshu Chittora's library](https://github.com/pranshuchittora/react-native-duckdb), which I'm moving to DuckDB's stable C API and then to DuckDB 2.0. The test suite already runs on an Android emulator in CI. There is no release yet.

---

## Latest writing

<!-- WRITING:START -->
- [Memory is the budget; time is the price you pay to stay inside it](https://agarwal.systems/writing/field-notes/memory-is-the-budget-time-is-the-price) · Dec 2026
- [Months where nothing happens, days where months happen](https://agarwal.systems/writing/field-notes/months-where-nothing-happens) · Dec 2026
- [The Day WSL Lost My Ubuntu (And Why It Didn't Actually Lose Anything)](https://agarwal.systems/writing/field-notes/the-day-wsl-lost-my-ubuntu) · Aug 2026
- [Trust Boundaries Nobody Owns](https://agarwal.systems/works/publications/trust-boundaries-no-one-owns) · Aug 2026
<!-- WRITING:END -->

More at [agarwal.systems](https://agarwal.systems), including the series *Architecture of Information Systems* and *Trust Boundaries Nobody Owns*.

---

## Working with AI

- **MCP connectors.** A production connector lets Claude author, validate and preview data pipelines and dashboards against a user's own data. The hard part is scoping the tools, carrying identity and access through to the agent, and keeping the human's accept step inside the app.
- **Spec first.** I write the design doc and the invariants; the model implements against them; review checks the result against the spec. That is how I build components in Rust and C#, which are outside my daily stack. What I own there is the contract: what a run is, what a retry may repeat, and what must never be lost.

---

**Mostly:** Python · TypeScript · Go · DuckDB · Polars · SQLMesh · PostgreSQL · React · H3 · AWS

<details>
<summary><b>Full stack list</b></summary>

| | |
| --- | --- |
| **Data** | DuckDB and DuckDB-WASM, Polars, SQLMesh, Parquet and Arrow, PostgreSQL, Flyway, medallion layering |
| **Geospatial and graphs** | H3, GTFS, IFC, NetworkX, GBIF |
| **Backend** | TypeScript, Node, Express, Python, FastAPI, Go, BullMQ and Redis |
| **Frontend** | React, Tailwind, three.js, Web Workers, OPFS |
| **Platform** | AWS, OpenTofu, GitHub Actions, Turborepo, pnpm workspaces, Changesets, Grafana |
| **Specified and reviewed, not hand-written** | Rust, C# (.NET and WPF), SvelteKit, MapLibre GL |

</details>

<sub>Writing: <a href="https://agarwal.systems">Architecture of Information Systems</a> · shreyas@agarwal.systems</sub>
