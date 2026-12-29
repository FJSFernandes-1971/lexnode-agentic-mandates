# RICARDIAN BOUNDED AGENT MANDATE WRAPPER (`BoundedAgentMandate.v1`)

- **Classification:** Legal-Engineering Specification & Contractual Stress-Test (Open Ricardian Building Block — `LexCorpus` / `DAOIP-5` / `EIP-4824` Compatible)
- **Template Version:** `0.2.0`
- **Cryptographic Coupling:** Canonical UTF-8 (LF-normalized) `keccak256` digest anchored in `ricardianAnchor.governingProseKeccak256` and bound via EIP-712 Typed Structured Data attestation.

---

## PREAMBLE & INTERPRETIVE NOTICE

This Ricardian Instrument ("**Mandate Prose**") forms the human-readable legal-engineering layer of a dual-artifact **Bounded Agent Mandate (`BoundedAgentMandate.v1`)**. It operates strictly in conjunction with its cryptographically linked JSON Policy Payload ("**Machine Policy**", identified by `mandatePayloadKeccak256`). In the event of any discrepancy between permissive natural-language phrasing and a stricter quantitative or technical ceiling in the Machine Policy (or an on-chain Safe / Zodiac Roles Modifier), **the stricter deterministic constraint prevails (*fail-closed precedence*)**.

---

## ARTICLE 1 — IDENTITIES & INSTRUMENTAL CHARACTERIZATION

1.1. **Delegating Principal ("Principal"):** `{{PRINCIPAL_DAO_NAME}}`, operating through legal wrapper type `{{LEGAL_WRAPPER_TYPE}}` (Jurisdiction ISO: `{{JURISDICTION_ISO}}`), acting pursuant to governance authorization `{{AUTHORIZING_PROPOSAL_ID}}` and anchored at treasury/multisig address `{{TREASURY_SAFE_ADDRESS}}` on Chain ID `{{CHAIN_ID}}`.

1.2. **Designated Software Instrument ("Agent"):** Autonomous or semi-autonomous AI runtime identified as `{{AGENT_HANDLE}}`, operating exclusively via segregated delegate address `{{AGENT_DELEGATE_ADDRESS}}` within execution environment `{{EXECUTION_ENVIRONMENT}}`.

1.3. **No Independent Legal Personality & Non-Partnership Clause:**
   (a) The Agent is an **instrumental software tool without independent legal personality, fiduciary capacity, or general agency authority** (`INSTRUMENTAL_SOFTWARE_TOOL_WITHOUT_LEGAL_PERSONALITY`).
   (b) Nothing in this Mandate, nor any message, signature, or transaction emitted by `{{AGENT_DELEGATE_ADDRESS}}`, shall be construed to form a general partnership, joint venture, or unincorporated association with joint-and-several personal liability among governance tokenholders, forum voters, or passive contributors of the Principal.

---

## ARTICLE 2 — DETERMINISTIC EXECUTION SCOPE & HARD CEILINGS

2.1. **Authorized Execution Mode:** `{{EXECUTION_MODE}}`.

2.2. **Financial & Smart-Contract Ceilings:**
   - Settlement Denomination: `{{DENOMINATION_ASSET}}`
   - Maximum Per-Transaction Ceiling: `{{MAX_PER_TX_AMOUNT}}`
   - Maximum Rolling 24-Hour Ceiling: `{{MAX_ROLLING_24H_AMOUNT}}`
   - Maximum Cumulative Mandate Ceiling: `{{MAX_CUMULATIVE_AMOUNT}}`
   - Allowlisted Target Contracts: `{{ALLOWED_TARGET_CONTRACTS}}`
   - Allowlisted Function Selectors: `{{ALLOWED_FUNCTION_SELECTORS}}`

2.3. **Strict Prohibition of *Ultra Vires* & Recursive Sub-Delegation:**
   Any commitment, off-chain representation, or smart-contract call exceeding Section 2.2 or violating `fiduciaryAndLiabilityBounds.prohibitedActions` is *void ab initio* as against the Principal. Unless explicitly authorized in the Machine Policy (`subDelegationAllowed: true`), the Agent is strictly prohibited from spawning secondary external agents with signing, spending, or sub-contracting authority.

---

## ARTICLE 3 — TRANSNATIONAL IP, NOVELTY & CONFIDENTIALITY GUARDRAILS (PCT / TRIPS)

3.1. **Pre-Filing Novelty Preservation (`noveltyPreservationMode: {{NOVELTY_PRESERVATION_MODE}}`):**
   Where active, the Agent is strictly barred from publishing, broadcasting, indexing, or transmitting unfiled inventive disclosures, molecular/chemical structures, confidential assay data, or trade secrets (within the meaning of **TRIPS Agreement Article 39**, the **Paris Convention**, and the **Patent Cooperation Treaty (PCT)**) to any public forum, unencrypted IPFS/Arweave gateway, open knowledge graph, or non-Zero-Data-Retention (non-ZDR) inference API.

3.2. **Inference Provenance:**
   The Agent runtime SHALL enforce `zeroDataRetentionRequired: {{ZDR_REQUIRED}}` across all permitted model families (`{{ALLOWED_MODEL_FAMILIES}}`) so automated processing does not constitute a novelty-destroying public disclosure prior to provisional or PCT filing.

3.3. **Work-Product Attribution:**
   Default intellectual property allocation for outputs generated within the scope of this Mandate is governed by `{{DEFAULT_WORK_PRODUCT_POLICY}}`.

---

## ARTICLE 4 — ORACLE LIVENESS, FAIL-CLOSED CIRCUIT BREAKERS & HITL ESCALATION

4.1. **Oracle Sanity & Staleness Halt:**
   Automated execution requiring external state or price feeds MUST halt immediately (`onOracleFailure: "HALT_AND_ESCALATE"`) whenever feed latency exceeds `{{MAX_ORACLE_STALENESS_SECONDS}}` seconds or cross-source deviation exceeds `{{MAX_CROSS_FEED_DEVIATION_BPS}}` basis points.

4.2. **Mandatory Human-in-the-Loop (HITL) Sign-Off:**
   Any action equal to or exceeding `{{ESCALATION_THRESHOLD_AMOUNT}}` `{{DENOMINATION_ASSET}}`, or matching any event listed in `humanInTheLoopTriggers.mandatoryHumanSignoffEvents`, SHALL freeze in staging until approved by at least `{{QUORUM_APPROVERS_REQUIRED}}` human reviewer(s) within `{{ESCALATION_SLA_HOURS}}` hours. Upon SLA expiration without quorum approval, the runtime MUST execute `ABORT_AND_REVERT_STAGED_ACTION`.

---

## ARTICLE 5 — SUNSET, EMERGENCY REVOCATION & ARBITRATION FALLBACK

5.1. **Hard Sunset (No Silent Renewal):**
   This Mandate enters into effect at `{{EFFECTIVE_FROM_UTC}}` and expires automatically at `{{EXPIRES_AT_UTC}}` (recommended `<= 180` calendar days). Silent or agent-initiated renewal is invalid.

5.2. **Unilateral Emergency Circuit Breaker (`1-of-N`):**
   Any single emergency signer designated in `disputeAndRevocation.emergencyRevocationSigners` may pause or revoke this Mandate instantaneously without awaiting full governance quorum.

5.3. **Dispute Resolution & Deadlock Unwind:**
   Machine-to-machine (M2M) SLA or Mandate scope disputes are routed to `{{ARBITRATION_FORUM}}`. If arbitral quorum or a final ruling is not reached within the designated liveness window, `{{DEADLOCK_FALLBACK_MECHANISM}}` executes deterministically.

---

> Prepared via Project LexNode (AI-Assisted Legal Engineering Pipeline, human-validated by Senior International Counsel - OAB/SP). For governance analysis and technical specification purposes; does not constitute formal local legal representation outside Brazil.
