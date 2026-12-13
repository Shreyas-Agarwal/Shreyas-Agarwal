<h1 align="center">Shreyas Agarwal</h1>

<p align="center">
  Lead engineer and technical product manager<br>
  System design · data platforms · AI integration
</p>

<p align="center">
  <a href="https://agarwal.systems"><img src="https://img.shields.io/badge/Portfolio-24292f?style=flat-square" alt="Portfolio" /></a>
  <a href="https://linkedin.com/in/shreyasagarwal01"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
</p>

I came to software from computational ecology, modelling how plant–pollinator networks hold together and how they fail under perturbation. I still approach systems the same way: follow the information, find where it breaks, and fix the flow before the friction becomes normal.

Today I design and lead the engineering of a product suite for construction and infrastructure data at a small B2B SaaS company. I shape what it should do and for whom, design what has to be true for it to keep working, and write the highest-value parts myself.

---

## Transit Intelligence

**[Live site](https://transit.agarwal.systems)** · [Code](https://github.com/Shreyas-Agarwal/transit-intelligence)

Most transit software is built for passengers. This looks at the network itself: where it breaks, and how a delay spreads. Phase 1 covers Zurich, from the published timetable.

<p align="center">
  <a href="https://transit.agarwal.systems/delays"><img src="assets/delay-cascade.gif" width="800" alt="Animated map of Zurich: one tram held for 8 minutes at Paradeplatz, and the delay spreading to 17 other trips" /></a><br>
  <sub>Hold one tram at Paradeplatz for 8 minutes, and 17 other trips run late. Simulated on the timetable. <a href="https://transit.agarwal.systems/delays">Try your own</a></sub>
</p>

- **Busy is not the same as fragile.** [43 of 1,528 stations](https://transit.agarwal.systems/analysis) are single points of failure on weekdays (walks up to 250 m). None of the 12 most central is among the 10 worst.
- **A few extra minutes matter.** In [simulation](https://transit.agarwal.systems/delays) at 07:00, 53% of 5-minute holds delay no other trip. At 8 minutes, only 21% do.
- **Delays don't land where they start.** Lateness collects around HB, Bellevue and Paradeplatz, but the holds that pass on the most are at stops such as Brunaustrasse and Museum Rietberg.

These come from scheduled timetables, not observed delays. Built with Rust, Python, Polars, FastAPI, SvelteKit and DuckDB-WASM. Next: all of Switzerland, then real time.

Smaller projects: [go-event-lab](https://github.com/Shreyas-Agarwal/go-event-lab) (concurrency and event-processing benchmarks in Go) and [lakehouse-engineering-lab](https://github.com/Shreyas-Agarwal/lakehouse-engineering-lab) (one system implemented from Pandas through to Spark).

---

## Work

Most of it is private, so it is described by problem area.

- **Quantity and cost.** BIM-based quantity takeoff, bills of quantities and running-account bills.
- **Progress tracking.** Progress on a model or a location breakdown, connected to billing.
- **Analytics.** Pipelines from raw source data to curated datasets, with dashboards on top.
- **Automation and notifications.** No-code jobs, and telling the right people what changed in their design tools.

| | |
| --- | --- |
| **30 s → 3 s** | Dashboard load time, after moving the analytics engine into the browser |
| **1 week** | A shared UI library built, published and adopted across three products |

## AI integration

- **MCP connectors.** A production connector lets Claude author, validate and preview data pipelines and dashboards against a user's own data. The work is in tool design and scoping, in how identity and access carry through to the agent, and in keeping the human accept step inside the app.
- **Agent features.** Provider-agnostic agent loops, tool registries, a model gateway with usage accounting, and fixture-based evaluation.
- **Building with AI.** I write the design doc and the invariants first, the model implements against them, and review checks the result against the spec. That is how components in languages outside my daily stack, such as Rust and C#, are built. What I own there is the contract: what a run is, what a retry may repeat, and what must never be lost.

## Stack

<p>
  <img src="https://skillicons.dev/icons?i=ts,py,go,react,nodejs,fastapi,postgres,redis,aws,docker,githubactions,linux&theme=dark" alt="TypeScript, Python, Go, React, Node.js, FastAPI, PostgreSQL, Redis, AWS, Docker, GitHub Actions, Linux" />
</p>

| | |
| --- | --- |
| **Data** | DuckDB and DuckDB-WASM, SQLMesh, Parquet, bronze/silver/gold layering, PostgreSQL, Flyway |
| **Backend** | TypeScript, Node, Python, FastAPI, Go, gRPC |
| **Frontend** | React, Web Workers, OPFS caching |
| **Platform** | AWS, Fargate, OpenTofu, GitHub Actions, Turborepo, pnpm workspaces |
| **AI** | MCP servers, agent loops, tool registries, model gateways, evaluation harnesses |
| **Specified and reviewed, not hand-written** | Rust, C# desktop and Revit components |
