# INSTANTIATED RICARDIAN MANDATE — `BAM-DESCI-PRIORART-2027-001`

- **Classification:** Legal-Engineering Specification & Contractual Stress-Test (Reference Instance)
- **Mandate Identifier:** `BAM-DESCI-PRIORART-2027-001`
- **Normative Schema:** `BoundedAgentMandate.v1`

---

## ARTICLE 1 — IDENTITIES & INSTRUMENTAL CHARACTERIZATION

1.1. **Delegating Principal ("Principal"):** `BioCommons Research Collective`, operating through legal wrapper type `SWISS_VEREIN` (Jurisdiction ISO: `CH`), acting pursuant to governance authorization `snapshot:0x4f91c2a7e8b10394a5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f701` and anchored at treasury/multisig address `0x1111111111111111111111111111111111111111` on Chain ID `1`.

1.2. **Designated Software Instrument ("Agent"):** Autonomous prior-art and IP novelty screening node `lexnode-priorart-auditor-01`, operating exclusively via segregated zero-fund delegate address `0xB2c13a6E1C34D95d5bc0c7d34D42d5260F11A622` within `LOCAL_AIRGAPPED_WORKSTATION`.

1.3. **No Independent Legal Personality & Non-Partnership Clause:**
The Agent is characterized strictly as `INSTRUMENTAL_SOFTWARE_TOOL_WITHOUT_LEGAL_PERSONALITY`. No attestation or staged triage output emitted by `0xB2c13a6E1C34D95d5bc0c7d34D42d5260F11A622` binds individual tokenholders or implies general partnership formation.

---

## ARTICLE 2 — DETERMINISTIC EXECUTION SCOPE (`OFFCHAIN_EIP712_ATTESTATION_ONLY`)

- **Settlement Denomination:** `USDC`
- **Per-Transaction / Rolling 24h / Cumulative Spend Ceilings:** `0` / `0` / `0` (Zero autonomous treasury spend)
- **Allowlisted Target Contracts & Selectors:** `[]` / `[]`
- **Sub-Delegation:** Strictly prohibited (`subDelegationAllowed: false`).

---

## ARTICLE 3 — TRANSNATIONAL IP, NOVELTY & CONFIDENTIALITY GUARDRAILS (PCT / TRIPS)

- **Pre-Filing Novelty Preservation (`noveltyPreservationMode: true` & `preFilingPublicEgressBlocked: true`):** The Agent is barred from transmitting unfiled patent claims, molecular structures, clinical/assay payloads, or private treasury negotiation terms to public networks, open LLM-mediated knowledge graphs, or non-ZDR endpoints prior to provisional patent filing under the PCT / Paris Convention / TRIPS Art. 39 framework.
- **Zero-Data-Retention Inference:** Mandatory (`zeroDataRetentionRequired: true`, allowed family: `enterprise-zdr-llm-v1`).
- **Work-Product Policy:** `ASSIGN_TO_DAO_LEGAL_WRAPPER`.

---

## ARTICLE 4 — FAIL-CLOSED CIRCUIT BREAKERS & HUMAN-IN-THE-LOOP (HITL)

- **Oracle Liveness Bounds:** Max staleness `900` seconds; max cross-feed deviation `100` bps; failure mode `HALT_AND_ESCALATE`.
- **Mandatory HITL Quorum:** Threshold `0` `USDC`; any external post/proposal, new counterparty, cross-border IP assignment, oracle anomaly, low-confidence clause, or dispute trigger freezes in staging until signed off by `2` human reviewers within `48` hours, defaulting to `ABORT_AND_REVERT_STAGED_ACTION` on timeout.

---

## ARTICLE 5 — SUNSET, EMERGENCY REVOCATION & ARBITRATION FALLBACK

- **Effective Window (180-Day Hard Sunset):** `2027-01-01T00:00:00Z` through `2027-06-30T00:00:00Z`.
- **1-of-N Emergency Pause Signers:** `0x3333333333333333333333333333333333333333`, `0x4444444444444444444444444444444444444444`.
- **Arbitration & Deadlock Escape Hatch:** `KLEROS_GENERAL_OR_TECHNICAL_COURT` — Automatic mandate freeze and return of escrowed bounty funds to Principal Safe after 21 calendar days without arbitral ruling.

---

> Prepared via Project LexNode (AI-Assisted Legal Engineering Pipeline, human-validated by Senior International Counsel - OAB/SP). For governance analysis and technical specification purposes; does not constitute formal local legal representation outside Brazil.
