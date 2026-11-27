<a href="https://adarishashank.github.io"><picture><source media="(max-width: 640px)" srcset="assets/hero-narrow.svg"><img src="assets/hero.svg" width="100%" alt="Shashank Adari, Lead Data Engineer. 5+ years on Microsoft Azure for PepsiCo, Mars and a Fortune 500 manufacturer."></picture></a>

**I move enterprise data estates onto Azure Databricks and Unity Catalog, then hand the business proof that every number still matches.**

Over 5+ years I have designed, built and run batch and real-time data platforms on Microsoft Azure, from source ingestion through governed lakehouse layers to the dashboards and downstream systems that depend on them. Today I am Technical Lead, Data Engineering at Cliff Systems LLP, delivering PepsiCo's Azure data platform modernization across Europe, APAC and Africa, and owning architecture, development standards, CI/CD and validation through production sign-off.

<a href="https://adarishashank.github.io/static/resume/Shashank_Adari_Resume.pdf"><img src="assets/link-download-cv.svg" height="40" alt="Download CV"></a> <a href="https://adarishashank.github.io"><img src="assets/link-portfolio.svg" height="40" alt="Portfolio"></a> <a href="https://www.linkedin.com/in/shashankadari/"><img src="assets/link-linkedin.svg" height="40" alt="LinkedIn"></a> <a href="mailto:saishashankadari@gmail.com"><img src="assets/link-email.svg" height="40" alt="Email"></a>

## Outcomes

| Result | What I delivered | For |
|---|---|---|
| **51 billion rows, 1-hour window** | A config-driven Unity Catalog → ADLS Delta sync framework designed for a 51-billion-row fact table inside a 1-hour, event-triggered load window, with full-refresh and MERGE modes, parallel fan-out, run-overlap protection, dry-run mode and tiered verification. | PepsiCo |
| **Audit-ready sign-off** | The migration sign-off framework: schema comparison, row counts and SHA-256 multiset row-hash reconciliation across Databricks workspaces, with variance-threshold gating. The independent validation team approves tables for production on its evidence. | PepsiCo |
| **4 regions migrated** | Teradata workloads moved to Azure Databricks and Unity Catalog across Europe, Asia-Pacific, Africa / Middle East / South Asia and North America, owning source-to-target data parity through go-live. | Fortune 500 global manufacturer |
| **739 → within 256** | ARM template parameterization re-engineered to fit Azure's 256-parameter limit, unblocking Azure Data Factory CI/CD. | PepsiCo |
| **35% less material wastage** | The real-time IoT telemetry pipelines (IoT Hub, Event Hubs, Stream Analytics, Azure Data Explorer) behind the Digital Twin manufacturing program that achieved it. | Mars Global |
| **20% lower cost, 30% better performance** | Led the Azure PaaS optimization initiative. | Mars Global |

## Public work

| Work | What it shows |
|---|---|
| [**This portfolio is a data pipeline**](https://adarishashank.github.io) ([code](https://github.com/adarishashank/adarishashank.github.io)) | My site is built the way I build data platforms: a Python pipeline with bronze, silver and gold layers and data-quality checks that fail the build, deployed by GitHub Actions every night. |
| [**pbi-validator**](https://github.com/adarishashank/pbi-validator) | End-to-end Power BI report validation: it compares two reports in headless Chromium, produces screenshot and data diffs, and uses AI to triage the differences. |
| [**Teradata2DDL**](https://adarishashank.github.io/Teradata2DDL/) ([code](https://github.com/adarishashank/Teradata2DDL)) | Paste Teradata DDL and get Databricks DDL back, with an explanation of every change. One HTML file that runs in the browser. |
| [**Teradata → Databricks Schema Harvester**](https://github.com/adarishashank/TD_ADB-Conversion-Tool) | Reads Teradata column metadata for a list of tables and generates Unity Catalog `CREATE TABLE` DDL with a type-mapping workbook. |
| [**Comparing two tables without ORDER BY**](https://adarishashank.github.io/blog/comparing-tables-without-order-by/) | The method behind my migration sign-off work: a multiset of SHA-256 row hashes shows exactly which rows differ, ignores row order and still catches duplicates. |

## How I lead

- **Own delivery end to end.** Architecture, development standards, CI/CD and validation through production sign-off, coordinating contractor developers and cross-functional workstream owners.
- **Write the rules down.** Defined the Unity Catalog and Synapse migration playbook: governed external-location access, clone-versus-CTAS copy strategy, Delta transaction-log recovery from checkpoints, and T-SQL → Spark SQL semantic-parity rules (null handling, case sensitivity, key normalization, aggregation order).
- **Raise the team's ceiling.** Authored a six-volume Databricks enablement series (Unity Catalog, migration, compute, PySpark, performance tuning, SQL) with AI-assisted authoring, and was named Buddy Champion at Accenture for mentoring new joiners.

## AI-augmented engineering

- **Model evaluation.** I evaluate frontier LLMs (Claude, ChatGPT, Grok, Mistral and others) across fast System 1 and reasoning System 2 models for engineering use cases.
- **Agents and MCP.** I build with LLM agents, agentic workflows and Model Context Protocol (MCP) integrations for Databricks and Power BI, across migration, audit and validation work.
- **Guardrailed rollout.** Led AI adoption for project teams (LLM-assisted code generation, code review, platform audits and documentation) with restricted Databricks data access for AI tools, project-level verification rules for generated output, dry-run defaults and human review before anything reaches production.

## Platform blueprint

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#1c1c26', 'primaryTextColor': '#f5f5f7', 'primaryBorderColor': '#33333f', 'lineColor': '#8a8a9a', 'clusterBkg': '#0a0a0e', 'clusterBorder': '#262632', 'titleColor': '#c8ff3d'}}}%%
flowchart LR
    subgraph SRC["1 · Sources"]
        direction TB
        s1["Teradata · Hive Metastore<br/>Azure Synapse"]
        s2["SAP BW<br/>JDA / Blue Yonder feeds"]
        s3["IoT telemetry"]
    end
    subgraph ING["2 · Ingest and orchestrate"]
        direction TB
        i1["Azure Data Factory<br/>Event Grid"]
        i2["Databricks Workflows<br/>Delta control tables"]
        i3["IoT Hub · Event Hubs<br/>Kafka · Stream Analytics"]
    end
    subgraph LAKE["3 · Lakehouse"]
        direction TB
        b["Bronze<br/>Delta Lake on ADLS Gen2"] --> sv["Silver"] --> g["Gold · facts and dimensions"]
    end
    subgraph GOV["4 · Govern and validate"]
        direction TB
        u["Unity Catalog<br/>grants · external locations"]
        r["SHA-256 reconciliation<br/>sign-off gates"]
    end
    subgraph SRV["5 · Serve"]
        direction TB
        p["Power BI · Microsoft Fabric"]
        k["Azure Data Explorer<br/>(Kusto)"]
        d["Delta sync to<br/>downstream consumers"]
    end
    SRC --> ING --> LAKE --> GOV --> SRV
```

<details>
<summary>What I bring at each stage, from design to decommission</summary>

| Stage | What I bring |
|---|---|
| **Design** | Lakehouse and medallion architecture, dimensional models (facts and dimensions), development standards |
| **Build** | PySpark and Spark SQL pipelines, incremental MERGE and full-refresh loads, hash-based surrogate keys, error-quarantine tables, config-driven design with dry-run mode and run-overlap protection |
| **Orchestrate** | Databricks Workflows backed by Delta control tables; ADF and Event Grid gatekeeper pipelines that confirm every load in a dependency set before publishing completion events |
| **Ship** | Azure DevOps Repos and YAML pipelines, ARM templates, Databricks Asset Bundles, PowerShell release automation with exponential backoff and pre-flight gates |
| **Validate** | Schema comparison, row counts, SHA-256 multiset row-hash reconciliation with variance-threshold gating, freshness and volume audits |
| **Operate** | Azure Monitor, Log Analytics, Databricks system tables, Grafana, Datadog; Azure run-cost models built from rate-card pricing and pipeline-run telemetry |
| **Decommission** | A schema-usage audit combining Databricks system tables (query history, lineage, Unity Catalog audit) with workspace, job, pipeline and dashboard scans; a cross-repository inventory of ADLS storage dependencies |

</details>

## Stack

| Area | Tools |
|---|---|
| **Languages** | <img src="assets/stack/python.svg" width="69" height="30" alt="Python"> <img src="assets/stack/pyspark.svg" width="75" height="30" alt="PySpark"> <img src="assets/stack/spark-sql.svg" width="87" height="30" alt="Spark SQL"> <img src="assets/stack/t-sql.svg" width="62" height="30" alt="T-SQL"> <img src="assets/stack/kql.svg" width="49" height="30" alt="KQL"> <img src="assets/stack/powershell.svg" width="94" height="30" alt="PowerShell"> <img src="assets/stack/javascript.svg" width="90" height="30" alt="JavaScript"> |
| **Data platforms** | <img src="assets/stack/azure-databricks.svg" width="130" height="30" alt="Azure Databricks"> <img src="assets/stack/microsoft-fabric.svg" width="125" height="30" alt="Microsoft Fabric"> <img src="assets/stack/power-bi.svg" width="77" height="30" alt="Power BI"> <img src="assets/stack/delta-lake.svg" width="88" height="30" alt="Delta Lake"> <img src="assets/stack/unity-catalog.svg" width="109" height="30" alt="Unity Catalog"> <img src="assets/stack/adls-gen2.svg" width="92" height="30" alt="ADLS Gen2"> <img src="assets/stack/azure-synapse-analytics.svg" width="177" height="30" alt="Azure Synapse Analytics"> <img src="assets/stack/azure-data-explorer-kusto.svg" width="197" height="30" alt="Azure Data Explorer (Kusto)"> <img src="assets/stack/teradata.svg" width="80" height="30" alt="Teradata"> <img src="assets/stack/hive-metastore.svg" width="119" height="30" alt="Hive Metastore"> |
| **Processing and streaming** | <img src="assets/stack/apache-spark.svg" width="109" height="30" alt="Apache Spark"> <img src="assets/stack/structured-streaming.svg" width="160" height="30" alt="Structured Streaming"> <img src="assets/stack/apache-kafka.svg" width="108" height="30" alt="Apache Kafka"> <img src="assets/stack/azure-event-hubs.svg" width="133" height="30" alt="Azure Event Hubs"> <img src="assets/stack/azure-stream-analytics.svg" width="169" height="30" alt="Azure Stream Analytics"> <img src="assets/stack/azure-iot-hub.svg" width="110" height="30" alt="Azure IoT Hub"> <img src="assets/stack/azure-event-grid.svg" width="127" height="30" alt="Azure Event Grid"> <img src="assets/stack/azure-logic-apps.svg" width="130" height="30" alt="Azure Logic Apps"> |
| **Orchestration and DevOps** | <img src="assets/stack/azure-data-factory.svg" width="142" height="30" alt="Azure Data Factory"> <img src="assets/stack/databricks-workflows.svg" width="159" height="30" alt="Databricks Workflows"> <img src="assets/stack/azure-devops.svg" width="111" height="30" alt="Azure DevOps"> <img src="assets/stack/arm-templates.svg" width="118" height="30" alt="ARM templates"> <img src="assets/stack/databricks-asset-bundles.svg" width="182" height="30" alt="Databricks Asset Bundles"> <img src="assets/stack/databricks-cli.svg" width="113" height="30" alt="Databricks CLI"> <img src="assets/stack/git.svg" width="42" height="30" alt="Git"> |
| **Observability** | <img src="assets/stack/azure-monitor.svg" width="112" height="30" alt="Azure Monitor"> <img src="assets/stack/log-analytics.svg" width="107" height="30" alt="Log Analytics"> <img src="assets/stack/databricks-system-tables.svg" width="181" height="30" alt="Databricks system tables"> <img src="assets/stack/grafana.svg" width="73" height="30" alt="Grafana"> <img src="assets/stack/datadog.svg" width="77" height="30" alt="Datadog"> |
| **AI and LLM engineering** | <img src="assets/stack/llm-evaluation.svg" width="117" height="30" alt="LLM evaluation"> <img src="assets/stack/llm-agents.svg" width="95" height="30" alt="LLM agents"> <img src="assets/stack/model-context-protocol.svg" width="172" height="30" alt="Model Context Protocol"> <img src="assets/stack/agentic-workflows.svg" width="139" height="30" alt="Agentic workflows"> <img src="assets/stack/prompt-engineering.svg" width="148" height="30" alt="Prompt engineering"> <img src="assets/stack/ai-guardrails.svg" width="101" height="30" alt="AI guardrails"> |

## Career

### Cliff Systems LLP — Technical Lead, Data Engineering
*Hyderabad · Aug 2026 – Present · Client: PepsiCo, Azure data platform modernization across Europe, APAC and Africa*

<details>
<summary>What I'm delivering</summary>

- Lead the Hive Metastore → Unity Catalog migration of a pan-European retail-execution analytics platform; deliver the APAC supply-chain Teradata → Azure Databricks migration and a South Africa topline and COGS pipeline migration to Unity Catalog.
- Designed and built a config-driven Unity Catalog → ADLS Delta sync framework that publishes curated datasets to downstream consumers, designed for a 51-billion-row fact table within a 1-hour, event-triggered load window.
- Built the migration sign-off framework: schema comparison, row counts and SHA-256 multiset row-hash reconciliation across Databricks workspaces with variance-threshold gating, producing audit-ready evidence for production approval.
- Converted complex nested Teradata views and staging tables to Spark SQL and PySpark, re-pointing acquisition-layer views from legacy key tables to enterprise foundation master data through hash-based join keys, with production grant standards and automated QA checks.
- Modernizing the Azure Data Factory estate: leading the split of one factory into two regional factories (UK and US) and driving configuration parity across PreProd and Prod; unblocked CI/CD by re-engineering ARM template parameterization from 739 parameters to within Azure's 256-parameter limit.
- Built decommissioning and FinOps tooling: a schema-usage audit combining Databricks system tables with workspace, job, pipeline and dashboard scans; a cross-repository inventory of ADLS storage dependencies; and Azure run-cost models for production data applications.

</details>

### Accenture — Senior Analyst, Full-Stack Engineering
*Hyderabad · Aug 2021 – Jul 2026 · Clients: Mars Global and a Fortune 500 global manufacturer*

Progressed from platform support to development to migration engineering on Azure data platforms, with an accelerated promotion.

<details>
<summary>Teradata → Azure Databricks migration · Fortune 500 global manufacturer · Mar 2025 – Jul 2026</summary>

- Migrated Teradata workloads to Azure Databricks and Unity Catalog across four regions: analyzed BTEQ and KSH jobs and Teradata DDL, implemented Delta models in a layered medallion architecture, and built PySpark and Spark SQL pipelines with hash-based surrogate keys and error-quarantine tables.
- Built PySpark MERGE pipelines for SAP BW-origin tables and JDA / Blue Yonder supply-chain feeds, with automated staging validation and per-step freshness and volume audits.
- Replaced KSH and BTEQ orchestrators and trigger-file generation with Databricks Workflows backed by Delta control tables, alongside ADF and Event Grid gatekeeper pipelines that confirm every load in a dependency set through the ADF REST API before publishing completion events.
- Hardened ADF CI/CD release automation with PowerShell retry logic (exponential backoff, pre-flight gates) for control-plane eventual consistency, and root-caused cross-environment drift in trigger and Event Grid configuration.
- Owned source-to-target data parity through go-live, resolving count and type discrepancies from Teradata-to-Spark semantic differences (case sensitivity, numeric overflow) and Delta write concurrency, with documented root-cause analysis.

</details>

<details>
<summary>Digital Twin for Manufacturing, real-time IoT data platform · Mars Global · Sep 2022 – Feb 2025</summary>

- Built real-time telemetry pipelines on Azure IoT Hub, Event Hubs and Stream Analytics into Azure Data Explorer (Kusto) and SQL databases, powering a real-time manufacturing monitoring platform; the Digital Twin program reduced material wastage by 35%.
- Developed batch ETL in Azure Data Factory and automated alerting in Azure Logic Apps; built Angular dashboards and Power Apps front-ends for production users.
- Led an Azure PaaS optimization initiative that cut cost by 20% and improved system performance by 30%; automated PaaS deployments with Python and monitored the estate with Grafana and Datadog.

</details>

<details>
<summary>Azure PaaS platform engineering and support · Mars Global · Aug 2021 – Aug 2022</summary>

- Resolved 700 incidents and service requests within SLA for an enterprise Azure PaaS estate, documenting root cause in ServiceNow to prevent recurrence.
- Bridged business stakeholders and the development team, turning requirements into delivered changes; contributed to code reviews and knowledge-sharing sessions.

</details>

## Credentials

- **B.Tech, Computer Science and Engineering** — Koneru Lakshmaiah Education Foundation (KL University), Guntur · 2017 – 2021
- **Microsoft Certified: Azure Administrator Associate (AZ-104)** · 2023 – 2025
- **University Innovation Fellow** — Stanford d.school (Hasso Plattner Institute of Design), 2020 cohort: introduced a Week of Welcome for first-year students and a peer-learning program, and optimized university processes
- **Accelerated Promotion Award, Accenture** — recognized by the global management committee for client and business impact

---

<div align="center">

Happy to talk lakehouse migrations, Unity Catalog governance, streaming and AI-augmented data engineering.<br>
[LinkedIn](https://www.linkedin.com/in/adari-shashank/) &nbsp;·&nbsp; [Email](mailto:saishashankadari@gmail.com)

</div>
