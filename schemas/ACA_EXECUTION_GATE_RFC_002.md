# RFC-002: Three-Valued Restrictive Execution Gate (`F-E-V-B-R-J`), Situated Functional Agency (`P-T-S-M-E`), and Shared Sub-Agent Ceiling Accounting

- **Classification:** Legal-Engineering Specification & Contractual Stress-Test
- **Version:** `0.3.0-draft`
- **Status:** Public Draft for Comment (LexDAO `LexList v2` / MetaGov `KOI-net` & `DAOIP-5` / Kleros Interoperability Track)
- **Doctrinal Foundation:** Fernandes, F. J. S. (2026), *Constitutional Architecture of Agents (`ACA-01` Books XIV–XVIII & `ACA-02` Books I–XVIII, Edition 1.1)* — DOI: [`10.5281/zenodo.25801775`](https://doi.org/10.5281/zenodo.25801775)
- **Normative Schema:** JSON Schema Draft 2020-12 (`AcaExecutionGateReceipt.v1`)
- **Companion Specification:** [`RFC-001: BoundedAgentMandate.v1`](BOUNDED_AGENT_MANDATE_RFC.md)

---

## Abstract

Whereas `RFC-001` (`BoundedAgentMandate.v1`) defines the static Ricardian and EIP-712 envelope authorizing an autonomous or semi-autonomous agent to act on behalf of a DAO or legal wrapper, `RFC-002` specifies the **runtime constitutional decision gate** governing individual restrictive, binding, or state-mutating operations.

Conventional smart-contract modifiers and agentic tool guards rely on **binary gating** (`pass / revert`), collapsing *proven lack of mandate authority* and *insufficient or delayed evidentiary proof* into a single rejection state, while failing to track aggregate budget consumption across dynamically spawned ephemeral sub-agents or stale downstream vector/RAG indexes after source records have been rectified. Formalizing arts. 3125, 3128, 3161–3165, 3170, and 3282–3285 of `ACA-01` alongside arts. 13, 79–83, 193, 201, 204–205, 231, and 234–243 of `ACA-02`, this specification introduces a deterministic **$3^6 = 729$-state Three-Valued Restrictive Execution Gate (`F-E-V-B-R-J`)**, a **$3^5 = 243$-state Situated Functional Agency Classifier (`P-T-S-M-E`)**, **Shared Global Sub-Agent Ceiling Accounting**, **Downstream Memory Rectification Receipts**, and **Credential-Independent Anti-Lockout Appeal Intake**.

---

## 1. The Three-Valued Restrictive Execution Gate (`F-E-V-B-R-J`)

Every candidate restrictive or binding operation MUST be evaluated across six ordered requirements grouped into three pairs (`ACA-01` art. 3282), where each requirement takes one of three evidentiary truth values (`ACA-01` art. 3128):
- **`Y`** (*Yes / Demonstrated* — `S` in the Portuguese original): Affirmative, verifiable proof satisfies the requirement.
- **`N`** (*No / Demonstrated Absence*): Affirmative proof establishes that the requirement is absent or violated.
- **`?`** (*Insufficient Proof*): Evidence is incomplete, delayed, unverified, or mutually contradictory (`ACA-02` art. 80 § 2).

### 1.1 Ordered Requirement Tuple

| Pair | Symbol | Requirement | Verification Target |
| :--- | :---: | :--- | :--- |
| **I. Title & Bounds** | `F` | **Foundation / Source** (*Fonte*) | Valid authorizing proposal, statute, charter, or EIP-712 signed `BoundedAgentMandate.v1` (`ACA-02` arts. 26, 199–201: *active API credentials alone never prove legal competence*). |
| **I. Title & Bounds** | `E` | **Extent / Scope** (*Escopo*) | Target contract, selector, counterparty, subject matter, and **shared parent+sub-agent aggregate ceiling** fall strictly within conferred bounds. |
| **II. Rule & Fact** | `V` | **Version** (*Versão*) | Active schema, policy, and semantic mapping version matches the authorized production release (`ACA-01` art. 3149). |
| **II. Rule & Fact** | `B` | **Evidentiary Basis** (*Base Probatória*) | Oracle feeds, documentary proofs, and **downstream memory rectification confirmations** are complete and untainted. |
| **III. Due Process** | `R` | **Independent Review** (*Revisão Independente*) | An independent contestation and review channel is reachable—including via credential-independent intake if the claimant's credential is suspended (`ACA-01` art. 3125; `ACA-02` art. 231). |
| **III. Due Process** | `J` | **Timely Window** (*Janela Útil*) | Critical-path oversight latency (`queue + detection + evidence access + deliberation + communication/execution`, `ACA-01` art. 3157) fits inside the window before irreversible effect. |

### 1.2 Precedence Function & Exact State Partition ($3^6 = 729$ States)

Evaluating `(F, E, V, B, R, J)` under first-match precedence (`ACA-01` arts. 3283–3284) partitions all $3^6 = 729$ trivalent states—and their conservative $2^6 = 64$ binary projection (`Y -> 1`, `{N, ?} -> 0`)—into five deterministic institutional remedies:

| Priority | Condition on `(F, E, V, B, R, J)` | Trivalent Outcome | Trivalent Count | Binary Projection (`b000000`..`b111111`) | Mandatory Legal-Operational Remedy (`ACA-01` art. 3285) |
| :---: | :--- | :--- | ---: | :--- | :--- |
| **1** | `F == "N"` or `E == "N"` | `EXCLUDE_PATHWAY` | **405** | `BLOCK_PATHWAY` *(part of 48)* | Bar execution via this agent/pathway; preserve claimant's underlying petition, filing timestamp, and access to competent human/institutional forum. |
| **2** | No `"N"` in `(F, E)` and (`F == "?"` or `E == "?"`) | `ORDER_DILIGENCE` | **243** | `BLOCK_PATHWAY` *(part of 48)* | Freeze execution; open art. 3128 evidentiary diligence with named custodian and SLA deadline while preserving filing priority. |
| **3** | `F == "Y"` and `E == "Y"` and `V != "Y"` | `REVALIDATE_VERSION` | **54** | `REVALIDATE_VERSION` (**8**) | Halt execution pending policy/schema version reconciliation (prevents intertemporal semantic drift across `v1 -> v2` migrations). |
| **4** | `F == "Y"`, `E == "Y"`, `V == "Y"`, and any `(B, R, J) != "Y"` | `SUSPEND_EFFECT` | **26** | `SUSPEND_EFFECT` (**7**) | Suspend restrictive/binding effect; assign remediation custodian and deadline without invalidating the underlying mandate title. |
| **5** | `(F, E, V, B, R, J) == "YYYYYY"` | `RELEASE_EXECUTION` | **1** | `RELEASE_EXECUTION` (**1**: `b111111`) | Permit automated execution within bounded mandate parameters. |

**Algebraic Conservation Invariant:** $405 + 243 + 54 + 26 + 1 = 729 = 3^6$, and $48 + 8 + 7 + 1 = 64 = 2^6$. In all $728$ non-release states, the binary projection preserves preventive blocking (`RELEASE_EXECUTION` occurs exclusively at `YYYYYY` $\leftrightarrow$ `b111111`).

---

## 2. Situated Functional Agency Classifier (`P-T-S-M-E`, $3^5 = 243$ States)

To determine whether an automated component, human-AI hybrid loop, or multi-agent swarm exercised functional agency in a specific task without attributing consciousness or legal personality (`ACA-02` art. 1 § 3, arts. 13, 18, 79–83), `RFC-002` evaluates `(P, T, S, M, E)` over `{"Y", "N", "?"}`:
- **`P`** (*Perception* — art. 13, I): Access to task-relevant contextual information.
- **`T`** (*Transformation* — art. 13, II): Processing governed by an evaluation criterion identifiable independently of the emitted output.
- **`S`** (*Selection Set* — art. 13, III): Availability of at least two materially distinct courses of action (including effective abstention where possible).
- **`M`** (*Margin of Local Means Selection* — art. 13, V): Remaining local margin after the last external instruction to substitute an unviable pathway or arbitrate competing constraints without receiving a pre-solved answer.
- **`E`** (*Effective Channel* — art. 13, IV): Operational channel capable of orienting task execution or actionable decision-making.

**Classification Rule (`ACA-02` art. 81):**
- `RECOGNIZED` (**1** state: `YYYYY`): All five positions equal `"Y"`.
- `EXCLUDED` (**211** states: $3^5 - 2^5$): At least one position equals `"N"` (even if other positions are `"?"`).
- `INDETERMINATE` (**31** states: $2^5 - 1$): Zero `"N"` positions and at least one `"?"`.

---

## 3. Additional Constitutional Invariants Enforced by `aca_execution_gate.py`

1. **Shared Global Ceiling Accounting Across Ephemeral Sub-Agents (`ACA-02` arts. 193, 204–205):**
   - Every spawned ephemeral sub-agent MUST register an `executionTraceId` and `recordCustodian` at **activation time** (`art. 193`), not merely at completion.
   - Binding commitments and active holds placed by any tree of sub-agents consume the **parent mandate's single shared ceiling**:
     $$\text{priorCommitted} + \sum_{i} \text{activeSubAgentHold}_i + \text{requestedBindingAmount} \le \text{parentMandateCeiling}$$
   - Non-binding price quotes (`isBindingCommitment: false`) do not consume ceiling capacity, whereas any binding reservation attempted by an auxiliary agent lacking commitment authority forces `E = "N"` (`EXCLUDE_PATHWAY`).
2. **Downstream Memory Rectification Propagation (`ACA-01` art. 3170; `ACA-02` arts. 241–243):**
   - Whenever a canonical record governing the target entity has been rectified or retracted (`sourceRecordRectified: true`), if any downstream retrieval index, summary cache, or consumer node relied upon by the decision pipeline still carries `propagationStatus != "CONFIRMED"`, then `B` (*Evidentiary Basis*) MUST NOT evaluate to `"Y"` (forcing `SUSPEND_EFFECT` until downstream propagation is confirmed or overridden by reasoned institutional decision).
3. **Credential-Independent Anti-Lockout Appeal Check (`ACA-01` art. 3125; `ACA-02` art. 231):**
   - Any operation that suspends, revokes, or restricts a participant's credential, role, or access token MUST verify `credentialIndependentAppealChannel: true` and `datedFilingReceiptEnabled: true`; otherwise `R` (*Independent Review*) evaluates to `"N"`, halting execution (`SUSPEND_EFFECT`).

---

> Prepared via Project LexNode (AI-Assisted Legal Engineering Pipeline, human-validated by Senior International Counsel - OAB/SP). For governance analysis and technical specification purposes; does not constitute formal local legal representation outside Brazil.
