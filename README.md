<div align="center">

# Adari Durga Sai Shashank

**Lead Data Engineer · Azure Lakehouse · Real-Time Streaming · AI-Augmented Data Platforms**

Siddipet, Telangana, India &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/shashankadari/) &nbsp;·&nbsp; [Email](mailto:saishashankadari@gmail.com)

`Azure Databricks` `Apache Spark` `Structured Streaming` `Delta Lake` `Unity Catalog` `Microsoft Fabric` `Azure Data Factory` `Apache Kafka` `Azure Data Explorer` `LLM Agents` `MCP`

</div>

---

I design, build and run batch and real-time data platforms on Microsoft Azure, from source ingestion through governed lakehouse layers to the dashboards, real-time stores and downstream systems that consume them. Across 5+ years that has meant Azure Databricks, Delta Lake, Unity Catalog and Microsoft Fabric with PySpark and Spark SQL; Azure Data Factory, Event Grid and Databricks Workflows for orchestration; Azure DevOps for CI/CD; and Event Hubs, Stream Analytics and Azure Data Explorer (Kusto) for streaming.

**Now:** Technical Lead, Data Engineering at Cliff Systems LLP (client: PepsiCo). I lead the Hive Metastore → Unity Catalog migration of a pan-European retail-execution analytics platform, and deliver the APAC supply-chain Teradata → Azure Databricks migration and a South Africa topline and COGS pipeline migration to Unity Catalog, owning architecture, development standards, CI/CD and validation through production sign-off.

## Impact highlights

- **51-billion-row fact table, 1-hour event-triggered window.** Designed and built a config-driven Unity Catalog → ADLS Delta sync framework for it: Databricks notebook, JSON table registry and Azure Data Factory orchestrator, with full-refresh and MERGE modes, parallel fan-out, run-overlap protection, dry-run mode and tiered verification.
- **Audit-ready migration sign-off.** Built the sign-off framework (schema comparison, row counts and SHA-256 multiset row-hash reconciliation across Databricks workspaces, with variance-threshold gating) whose evidence the independent validation team uses to approve tables for production.
- **Four-region Teradata → Databricks migration.** Migrated Teradata workloads to Azure Databricks and Unity Catalog across Europe, Asia-Pacific, Africa / Middle East / South Asia and North America for a Fortune 500 global manufacturer, owning source-to-target data parity through go-live.
- **ARM template parameters: 739 → within Azure's 256 limit.** Re-engineered the parameterization to unblock Azure Data Factory CI/CD.
- **Real-time IoT for a Digital Twin program that cut material wastage 35%.** Built telemetry pipelines on Azure IoT Hub, Event Hubs and Stream Analytics into Azure Data Explorer (Kusto) and SQL databases, powering Mars Global's real-time manufacturing monitoring platform.
- **20% lower cost, 30% better system performance.** Led an Azure PaaS optimization initiative for Mars Global.

## End to end

```mermaid
flowchart TB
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
    subgraph LAKE["3 · Lakehouse: Delta Lake on ADLS Gen2"]
        direction LR
        b["Bronze"] --> sv["Silver"] --> g["Gold · facts and dimensions"]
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

| Stage | What I bring |
|---|---|
| **Design** | Lakehouse and medallion architecture, dimensional models (facts and dimensions), development standards |
| **Build** | PySpark and Spark SQL pipelines, incremental MERGE and full-refresh loads, hash-based surrogate keys, error-quarantine tables, config-driven design with dry-run mode and run-overlap protection |
| **Orchestrate** | Databricks Workflows backed by Delta control tables; ADF and Event Grid gatekeeper pipelines that confirm every load in a dependency set before publishing completion events |
| **Ship** | Azure DevOps Repos and YAML pipelines, ARM templates, Databricks Asset Bundles, PowerShell release automation with exponential backoff and pre-flight gates |
| **Validate** | Schema comparison, row counts, SHA-256 multiset row-hash reconciliation with variance-threshold gating, freshness and volume audits |
| **Operate** | Azure Monitor, Log Analytics, Databricks system tables, Grafana, Datadog; Azure run-cost models built from rate-card pricing and pipeline-run telemetry |
| **Decommission** | A schema-usage audit combining Databricks system tables (query history, lineage, Unity Catalog audit) with workspace, job, pipeline and dashboard scans; a cross-repository inventory of ADLS storage dependencies |

## How I lead

- **Own delivery end to end.** Architecture, development standards, CI/CD and validation through production sign-off, coordinating contractor developers and cross-functional workstream owners.
- **Write the rules down.** Defined the Unity Catalog and Synapse migration playbook: governed external-location access, clone-versus-CTAS copy strategy, Delta transaction-log recovery from checkpoints, and T-SQL → Spark SQL semantic-parity rules (null handling, case sensitivity, key normalization, aggregation order).
- **Raise the team's ceiling.** Authored a six-volume Databricks enablement series (Unity Catalog, migration, compute, PySpark, performance tuning, SQL) with AI-assisted authoring, and was named Buddy Champion at Accenture for mentoring new joiners.

## AI-augmented engineering

- **Model evaluation.** I evaluate frontier LLMs (Claude, ChatGPT, Grok, Mistral and others) across fast System 1 and reasoning System 2 models for engineering use cases.
- **Agents and MCP.** I build with LLM agents, agentic workflows and Model Context Protocol (MCP) integrations for Databricks and Power BI, across migration, audit and validation work.
- **Guardrailed rollout.** Led AI adoption for project teams (LLM-assisted code generation, code review, platform audits and documentation) with restricted Databricks data access for AI tools, project-level verification rules for generated output, dry-run defaults and human review before anything reaches production.

## Tech stack

**Languages**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B) ![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white) ![Spark SQL](https://img.shields.io/badge/Spark%20SQL-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white) ![T-SQL](https://img.shields.io/badge/T--SQL-CC2927?style=for-the-badge) ![KQL](https://img.shields.io/badge/KQL-0078D4?style=for-the-badge) ![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge) ![JavaScript](https://img.shields.io/badge/JavaScript-323330?style=for-the-badge&logo=javascript&logoColor=F7DF1E)

**Data platforms**

![Azure Databricks](https://img.shields.io/badge/Azure%20Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white) ![Microsoft Fabric](https://img.shields.io/badge/Microsoft%20Fabric-117865?style=for-the-badge) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge) ![Delta Lake](https://img.shields.io/badge/Delta%20Lake-00ADD4?style=for-the-badge&logo=delta&logoColor=white) ![Unity Catalog](https://img.shields.io/badge/Unity%20Catalog-1B3139?style=for-the-badge&logo=databricks&logoColor=FF3621) ![ADLS Gen2](https://img.shields.io/badge/ADLS%20Gen2-0078D4?style=for-the-badge) ![Azure Synapse Analytics](https://img.shields.io/badge/Azure%20Synapse%20Analytics-0078D4?style=for-the-badge) ![Azure Data Explorer (Kusto)](https://img.shields.io/badge/Azure%20Data%20Explorer%20%28Kusto%29-0078D4?style=for-the-badge) ![Teradata](https://img.shields.io/badge/Teradata-F37440?style=for-the-badge&logo=teradata&logoColor=white) ![Hive Metastore](https://img.shields.io/badge/Hive%20Metastore-FDEE21?style=for-the-badge&logo=apachehive&logoColor=black)

**Processing and streaming**

![Apache Spark](https://img.shields.io/badge/Apache%20Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white) ![Structured Streaming](https://img.shields.io/badge/Structured%20Streaming-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white) ![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white) ![Azure Event Hubs](https://img.shields.io/badge/Azure%20Event%20Hubs-0078D4?style=for-the-badge) ![Azure Stream Analytics](https://img.shields.io/badge/Azure%20Stream%20Analytics-0078D4?style=for-the-badge) ![Azure IoT Hub](https://img.shields.io/badge/Azure%20IoT%20Hub-0078D4?style=for-the-badge) ![Azure Event Grid](https://img.shields.io/badge/Azure%20Event%20Grid-0078D4?style=for-the-badge) ![Azure Logic Apps](https://img.shields.io/badge/Azure%20Logic%20Apps-0078D4?style=for-the-badge)

**Orchestration and DevOps**

![Azure Data Factory](https://img.shields.io/badge/Azure%20Data%20Factory-0078D4?style=for-the-badge) ![Databricks Workflows](https://img.shields.io/badge/Databricks%20Workflows-FF3621?style=for-the-badge&logo=databricks&logoColor=white) ![Azure DevOps](https://img.shields.io/badge/Azure%20DevOps-0078D4?style=for-the-badge) ![ARM Templates](https://img.shields.io/badge/ARM%20Templates-0078D4?style=for-the-badge) ![Databricks Asset Bundles](https://img.shields.io/badge/Databricks%20Asset%20Bundles-FF3621?style=for-the-badge&logo=databricks&logoColor=white) ![Databricks CLI](https://img.shields.io/badge/Databricks%20CLI-FF3621?style=for-the-badge&logo=databricks&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05033?style=for-the-badge&logo=git&logoColor=white)

**Observability**

![Azure Monitor](https://img.shields.io/badge/Azure%20Monitor-0078D4?style=for-the-badge) ![Log Analytics](https://img.shields.io/badge/Log%20Analytics-0078D4?style=for-the-badge) ![Databricks System Tables](https://img.shields.io/badge/Databricks%20System%20Tables-FF3621?style=for-the-badge&logo=databricks&logoColor=white) ![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white) ![Datadog](https://img.shields.io/badge/Datadog-632CA6?style=for-the-badge&logo=datadog&logoColor=white)

**AI and LLM engineering**

![LLM Evaluation](https://img.shields.io/badge/LLM%20Evaluation-7C3AED?style=for-the-badge) ![LLM Agents](https://img.shields.io/badge/LLM%20Agents-7C3AED?style=for-the-badge) ![Model Context Protocol](https://img.shields.io/badge/Model%20Context%20Protocol-000000?style=for-the-badge&logo=modelcontextprotocol&logoColor=white) ![Agentic Workflows](https://img.shields.io/badge/Agentic%20Workflows-7C3AED?style=for-the-badge) ![Prompt Engineering](https://img.shields.io/badge/Prompt%20Engineering-7C3AED?style=for-the-badge) ![AI Guardrails](https://img.shields.io/badge/AI%20Guardrails-7C3AED?style=for-the-badge)

## GitHub stats

![GitHub stats](https://github-readme-stats.vercel.app/api?username=adarishashank&show_icons=true&theme=dark)

![GitHub streak](https://streak-stats.demolab.com?user=adarishashank&theme=dark)

## Experience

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

## Education, certification and recognition

- **B.Tech, Computer Science and Engineering** — Koneru Lakshmaiah Education Foundation (KL University), Guntur · 2017 – 2021
- **Microsoft Certified: Azure Administrator Associate (AZ-104)** · 2023 – 2025
- **University Innovation Fellow** — Stanford d.school (Hasso Plattner Institute of Design), 2020 cohort: introduced a Week of Welcome for first-year students and a peer-learning program, and optimized university processes
- **Accelerated Promotion Award, Accenture** — recognized by the global management committee for client and business impact

---

<div align="center">

Happy to talk lakehouse migrations, Unity Catalog governance, streaming and AI-augmented data engineering.<br>
[LinkedIn](https://www.linkedin.com/in/adari-shashank/) &nbsp;·&nbsp; [Email](mailto:saishashankadari@gmail.com)

</div>
