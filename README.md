# Project LexNode — Bounded Agent Mandate & Constitutional Execution Gate Specifications (RFC-001 & RFC-002 / Release v0.3)

[![Classification](https://img.shields.io/badge/Classification-Legal--Engineering%20Specification-1e293b)](./schemas/BOUNDED_AGENT_MANDATE_RFC.md)
[![RFC-002](https://img.shields.io/badge/RFC--002-729--State%20Trivalent%20Execution%20Gate-0284c7)](./schemas/ACA_EXECUTION_GATE_RFC_002.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25801775.svg)](https://doi.org/10.5281/zenodo.25801775)
[![Schema](https://img.shields.io/badge/JSON%20Schema-Draft%202020--12-0f766e)](./schemas/bounded-agent-mandate.schema.json)
[![Attestation](https://img.shields.io/badge/Cryptography-EIP--712%20%2B%20Ricardian%20Keccak256-6366f1)](./tools/bam_verifier.py)
[![Interoperability](https://img.shields.io/badge/Alignment-EIP--4824%20%7C%20Zodiac%20%7C%20DAOIP--5%20%7C%20Kleros-3b82f6)](./schemas/BOUNDED_AGENT_MANDATE_RFC.md)

> **Applied Legal-Engineering & Agentic Governance Audits (RaaS Portal & 1-Page Scope PDF):** [https://fjsfernandes-1971.github.io/lexnode-agentic-mandates/](https://fjsfernandes-1971.github.io/lexnode-agentic-mandates/)

**Project LexNode** is an applied legal-engineering and algorithmic governance research node designing constitutional guardrails, dual-layer Ricardian mandates, machine-to-machine (M2M) contracting stress-tests, and transnational intellectual property / confidentiality protocols (PCT / Paris Convention / TRIPS framework) for autonomous AI agents interacting with Decentralized Autonomous Organizations (DAOs) and digital public infrastructure.

---

## Executive Overview

As DAOs and research collectives delegate operational execution—grant triage, treasury operations, M2M service procurement, knowledge-graph curation, and scientific prior-art screening—to autonomous AI systems, open-ended prompts and unscoped session keys introduce five structural legal and economic attack surfaces:

1. **Unintended General Partnership Spillover:** Loosely scoped agents acting on behalf of unwrapped or semi-wrapped collectives risk imputing joint-and-several liability to tokenholders or multisig signers.
2. **Hallucinated or *Ultra Vires* Commitments:** Prompt injection, reasoning drift, or recursive sub-agent spawning can trigger unauthorized expenditures or off-mandate contractual commitments.
3. **Oracle & State Desynchronization:** Stale feeds or spoofed off-chain attestations can induce mispriced automated settlements without fail-closed circuit breakers.
4. **Patent Novelty & Trade-Secret Destruction (PCT / TRIPS Art. 39):** In R&D and DeSci pipelines, transmitting unfiled technical disclosures, molecular structures, or assay data to public endpoints or open knowledge graphs can permanently destroy patentability prior to provisional filing.
5. **Arbitration Deadlock & Rogue Persistence:** Disputed M2M SLA deliverables require pre-wired unilateral pause authority (`1-of-N` emergency circuit breakers), hard `<= 180`-day sunset timestamps, and deterministic escrow unwind fallbacks.

**RFC-001 (`BoundedAgentMandate.v1`)** resolves these vectors through a **verifiable dual-layer Ricardian envelope**: pairing human-readable governing prose (`governingProseKeccak256`) with a deterministic, **EIP-712-signed** JSON Policy Payload enforceable across off-chain runtimes and on-chain Safe / Zodiac Roles Modifiers.

**RFC-002 (`AcaExecutionGateReceipt.v1`)** operationalizes the runtime decision engine from the *Constitutional Architecture of Agents (`ACA v1.1`, [DOI: 10.5281/zenodo.25801775](https://doi.org/10.5281/zenodo.25801775))*: replacing brittle binary `pass/revert` checks with a **$3^6 = 729$-state Three-Valued Restrictive Execution Gate (`F-E-V-B-R-J`)** (separating `405` *ultra vires* exclusions from `243` timestamp-preserving evidentiary diligence holds), a **$3^5 = 243$-state Situated Functional Agency Classifier (`P-T-S-M-E`)**, **Shared Global Ceiling Accounting across Spawned Ephemeral Sub-Agents**, **Downstream Memory Rectification Propagation**, and **Credential-Independent Anti-Lockout Appeal Guards**.

---

## Repository Architecture (`v0.3`)

| Artifact | Purpose |
| :--- | :--- |
| [**`schemas/BOUNDED_AGENT_MANDATE_RFC.md`**](./schemas/BOUNDED_AGENT_MANDATE_RFC.md) | **RFC-001 Full Specification:** Adversarial Threat Model, Dual-Layer Ricardian Binding, Operational Invariants, Normative JSON Schema (`BoundedAgentMandate.v1`), DeSci Reference Instance, and Contractual Stress-Test Checklist. |
| [**`schemas/ACA_EXECUTION_GATE_RFC_002.md`**](./schemas/ACA_EXECUTION_GATE_RFC_002.md) | **RFC-002 Full Specification (`ACA v1.1` Engine):** 729-State Three-Valued Restrictive Execution Gate (`F-E-V-B-R-J`), 243-State Situated Functional Agency (`P-T-S-M-E`), Shared Sub-Agent Global Ceilings, Memory Rectification Propagation, and Anti-Lockout Appeal Intake. |
| [**`schemas/bounded-agent-mandate.schema.json`**](./schemas/bounded-agent-mandate.schema.json) | **Standalone Mandate Schema (JSON Schema Draft 2020-12):** Machine-enforceable static mandate schema for CI/CD and EIP-4824 `daoURI` endpoints. |
| [**`schemas/aca-execution-gate.schema.json`**](./schemas/aca-execution-gate.schema.json) | **Standalone Execution Gate Schema (JSON Schema Draft 2020-12):** Runtime schema governing `AcaExecutionGateInput` bundles. |
| [**`templates/RICARDIAN_AGENT_MANDATE_TEMPLATE.md`**](./templates/RICARDIAN_AGENT_MANDATE_TEMPLATE.md) | **Open Ricardian Prose Wrapper:** Parameterized legal-engineering prose block (`LexCorpus` compatible) establishing non-partnership disclaimers, fail-closed machine precedence, PCT/TRIPS novelty embargoes, and `1-of-N` revocation. |
| [**`tools/bam_verifier.py`**](./tools/bam_verifier.py) | **Executable Verifier, Contractual Stress-Tester & EIP-712 Signer:** Python CLI verifying JSON Schema compliance, cross-field adversarial invariants, cross-platform LF-normalized Ricardian `keccak256` parity, and EIP-712 `ecrecover` delegate signatures. |
| [**`tools/aca_execution_gate.py`**](./tools/aca_execution_gate.py) | **Executable 1,054-State Constitutional Gate & Agency Verifier:** Python CLI exhaustively verifying all `729 + 64 + 243 + 18` `ACA v1.1` logic states and emitting deterministic `keccak256`-anchored runtime gate receipts. |
| [**`examples/desci_priorart_mandate.signed.json`**](./examples/desci_priorart_mandate.signed.json) | **Live Signed EIP-712 Attestation Bundle:** Reference DeSci prior-art & novelty-screening mandate signed by Project LexNode's segregated zero-fund test delegate (`0xB2c13a6E1C34D95d5bc0c7d34D42d5260F11A622`), paired with [**`examples/desci_priorart_mandate_prose.md`**](./examples/desci_priorart_mandate_prose.md). |
| [**`examples/ponte_migration_gate_receipt.json`**](./examples/ponte_migration_gate_receipt.json) | **Reference `RFC-002` Gate Receipt (*Ponte Association* Case):** Demonstrates automatic downgrade of `B` (`YYYYYY -> YYY?YY -> SUSPEND_EFFECT`) when a canonical record is rectified but a downstream RAG vector summary remains unconfirmed, while preserving filing priority. |

---

## 30-Second Cryptographic Verification Demo

Clone the repository and verify the signed DeSci reference bundle (requires Python 3.10+ and `eth-account`):

```bash
pip install -r requirements.txt

python tools/bam_verifier.py verify \
  --bundle examples/desci_priorart_mandate.signed.json \
  --prose examples/desci_priorart_mandate_prose.md \
  --schema schemas/bounded-agent-mandate.schema.json
```

Expected deterministic output:

```text
[PASS] Normative JSON Schema Validation (BAM-DESCI-PRIORART-2027-001 -> BoundedAgentMandate.v1)
[PASS] Contractual Stress-Test Invariants (Key Segregation, <=180d Sunset, PCT/TRIPS ZDR Parity)
[PASS] Ricardian Prose Keccak-256 Parity (0xd68e44531edc8d329e25f5b7eee190183d847190152ef6b80a69ff917222f31c)
[PASS] EIP-712 TypedData Signature Verified (ecrecover == 0xB2c13a6E1C34D95d5bc0c7d34D42d5260F11A622)
[VERIFIED] Dual-layer Ricardian & EIP-712 Bounded Agent Mandate is cryptographically intact.
```

To anchor and sign a custom mandate with your own segregated delegate key:

```bash
AGENT_PRIVATE_KEY="0x..." python tools/bam_verifier.py sign \
  --mandate examples/desci_priorart_mandate.json \
  --prose examples/desci_priorart_mandate_prose.md \
  --schema schemas/bounded-agent-mandate.schema.json \
  --out my_mandate.signed.json
```

To verify all 1,054 combinatorial logic states and evaluate an `RFC-002` runtime gate receipt:

```bash
python tools/aca_execution_gate.py selftest

python tools/aca_execution_gate.py evaluate \
  --input examples/ponte_migration_gate_input.json \
  --schema schemas/aca-execution-gate.schema.json \
  --out examples/ponte_migration_gate_receipt.json
```

---

## Ecosystem Interoperability Targets

- **MetaGov / KOI-net & DAOstar (`DAOIP-5`):** Pre-egress confidentiality, consent/retraction alignment for LLM-mediated knowledge networks (`telescope-koi-network`), and IP/novelty metadata guardrails for automated R&D grant pipelines (`OpenGrants`).
- **LexDAO (`LexCorpus` & `LexList v2` Agentic Testbed):** Open Ricardian building block + executable EIP-712 verifier extending classic DAO operating and contributor wrappers to bounded AI software instruments (`INSTRUMENTAL_SOFTWARE_TOOL_WITHOUT_LEGAL_PERSONALITY`).
- **Decentralized Arbitration & DeSci Working Groups:** Pre-wired dispute routing (Kleros ERC-792 / LexDAO Dispute Kit) with timelocked deadlock fallbacks and Zero-Data-Retention (ZDR) inference mandates for scientific collectives.

---

## Contributing & Peer Review

Feedback, adversarial teardown, and interoperability proposals from legal engineers, governance researchers, and protocol maintainers are welcome via GitHub Issues and Pull Requests.

---

> Prepared via Project LexNode (AI-Assisted Legal Engineering Pipeline, human-validated by Senior International Counsel - OAB/SP). For governance analysis and technical specification purposes; does not constitute formal local legal representation outside Brazil.
