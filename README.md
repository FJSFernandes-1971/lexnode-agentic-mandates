# Project LexNode — Bounded Agent Mandate Specification (RFC v1)

[![Classification](https://img.shields.io/badge/Classification-Legal--Engineering%20Specification-1e293b)](./schemas/BOUNDED_AGENT_MANDATE_RFC.md)
[![Schema](https://img.shields.io/badge/JSON%20Schema-Draft%202020--12-0f766e)](./schemas/bounded-agent-mandate.schema.json)
[![Interoperability](https://img.shields.io/badge/Alignment-EIP--712%20%7C%20EIP--4824%20%7C%20Zodiac%20%7C%20DAOIP--5-3b82f6)](./schemas/BOUNDED_AGENT_MANDATE_RFC.md)

**Project LexNode** is an applied legal-engineering and algorithmic governance research node designing constitutional guardrails, dual-layer Ricardian mandates, machine-to-machine (M2M) contracting stress-tests, and transnational intellectual property / confidentiality protocols (PCT / Paris Convention / TRIPS framework) for autonomous AI agents interacting with Decentralized Autonomous Organizations (DAOs) and digital public infrastructure.

---

## Executive Overview

As DAOs and research collectives delegate operational execution—grant triage, treasury operations, M2M service procurement, knowledge-graph curation, and scientific prior-art screening—to autonomous AI systems, open-ended prompts and unscoped session keys introduce severe legal and economic attack surfaces:

1. **Unintended General Partnership Spillover:** Loosely scoped agents acting on behalf of unwrapped or semi-wrapped collectives risk imputing joint-and-several liability to tokenholders or multisig signers.
2. **Hallucinated or *Ultra Vires* Commitments:** Prompt injection, reasoning drift, or recursive sub-agent spawning can trigger unauthorized expenditures or off-mandate contractual commitments.
3. **Oracle & State Desynchronization:** Stale feeds or spoofed off-chain attestations can induce mispriced automated settlements without fail-closed circuit breakers.
4. **Patent Novelty & Trade-Secret Destruction (PCT / TRIPS Art. 39):** In R&D and DeSci pipelines, transmitting unfiled technical disclosures, molecular structures, or assay data to public endpoints or open knowledge graphs can permanently destroy patentability prior to provisional filing.
5. **Arbitration Deadlock & Rogue Persistence:** Disputed M2M SLA deliverables require pre-wired unilateral pause authority (`1-of-N` emergency circuit breakers), hard sunset timestamps, and deterministic escrow unwind fallbacks.

**RFC-001 (`BoundedAgentMandate.v1`)** resolves these vectors through a **dual-layer Ricardian envelope**: pairing human-readable governing prose (`governingProseKeccak256`) with a deterministic, EIP-712-signable JSON Schema enforceable across off-chain runtimes and on-chain Safe / Zodiac Roles Modifiers.

---

## Repository Contents

| Artifact | Description |
| :--- | :--- |
| [**`schemas/BOUNDED_AGENT_MANDATE_RFC.md`**](./schemas/BOUNDED_AGENT_MANDATE_RFC.md) | **RFC-001 Full Specification:** Adversarial Threat Model, Dual-Layer Ricardian Binding, Operational Invariants, Normative JSON Schema (`BoundedAgentMandate.v1`), DeSci Reference Instance, and Contractual Stress-Test Checklist. |
| [**`schemas/bounded-agent-mandate.schema.json`**](./schemas/bounded-agent-mandate.schema.json) | **Standalone Normative Schema (JSON Schema Draft 2020-12):** Machine-enforceable validation schema ready for CI/CD, agent runtime pre-flight checks, and EIP-4824 `daoURI` publication. |

---

## Ecosystem Interoperability Targets

- **MetaGov / KOI-net & DAOstar (`DAOIP-5`):** Pre-egress confidentiality, consent/retraction alignment for LLM-mediated knowledge networks (`telescope-koi-network`), and IP/novelty metadata guardrails for automated R&D grant pipelines (`OpenGrants`).
- **LexDAO (`LexCorpus` & `LexList v2` Agentic Testbed):** Open Ricardian building block extending classic DAO operating and contributor wrappers to bounded AI software instruments (`INSTRUMENTAL_SOFTWARE_TOOL_WITHOUT_LEGAL_PERSONALITY`).
- **Decentralized Arbitration & DeSci Working Groups:** Pre-wired dispute routing (Kleros ERC-792 / LexDAO Dispute Kit) with timelocked deadlock fallbacks and Zero-Data-Retention (ZDR) inference mandates for scientific collectives.

---

## Quick Validation Example

Validate any candidate agent mandate JSON payload against [`schemas/bounded-agent-mandate.schema.json`](./schemas/bounded-agent-mandate.schema.json) using standard Draft 2020-12 validators (e.g., `ajv-cli` or Python `jsonschema`):

```bash
python -m json.tool schemas/bounded-agent-mandate.schema.json > /dev/null
```

---

## Contributing & Peer Review

Feedback, adversarial teardown, and interoperability proposals from legal engineers, governance researchers, and protocol maintainers are welcome via GitHub Issues and Pull Requests.

---

> Prepared via Project LexNode (AI-Assisted Legal Engineering Pipeline, human-validated by Senior International Counsel - OAB/SP). For governance analysis and technical specification purposes; does not constitute formal local legal representation outside Brazil.
