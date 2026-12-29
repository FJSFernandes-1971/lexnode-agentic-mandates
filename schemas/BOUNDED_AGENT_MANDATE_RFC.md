# RFC-001: Bounded Mandate Specification for Autonomous AI Agents Acting on Behalf of DAOs

- **Classification:** Legal-Engineering Specification & Contractual Stress-Test
- **Version:** `0.1.0-draft`
- **Status:** Public Draft for Comment (LexDAO / MetaGov / DeSci Interoperability Track)
- **Normative Schema:** JSON Schema Draft 2020-12 (`BoundedAgentMandate.v1`)
- **Cryptographic & Governance Alignment:** EIP-712 (Typed Structured Data), ERC-1271 (Contract Signatures), EIP-4824 (`daoURI`), Safe / Zodiac Roles Modifier, Kleros ERC-792 / Dispute Kit Compatibility

---

## Abstract

Decentralized Autonomous Organizations (DAOs) increasingly delegate operational workflows—grant triage, treasury rebalancing, bounty disbursement, machine-to-machine (M2M) service procurement, and scientific prior-art screening—to autonomous or semi-autonomous AI agents. Absent a deterministic legal-technical envelope, agentic execution exposes DAOs and contributors to **ultra vires commitments**, **unintended general partnership liability**, **oracle-induced treasury drainage**, and **premature public disclosure destroying patent novelty** under the Patent Cooperation Treaty (PCT) and TRIPS Article 39.

This specification defines a lean, dual-artifact **Bounded Agent Mandate (BAM)**: a human-readable Ricardian mandate coupled via cryptographic hash (`mandateProseHash`) to a machine-enforceable JSON Schema defining fiduciary boundaries, transactional ceilings, confidentiality/IP guardrails, human-in-the-loop (HITL) escalation triggers, and deterministic dispute/circuit-breaker mechanisms.

---

## 1. Adversarial Threat Model

Any mandate authorizing an AI system to sign messages, submit proposals, negotiate M2M SLAs, or trigger smart-contract calls must withstand five structural failure modes:

| Vector | Failure Mechanism | Required Mandate Control |
| :--- | :--- | :--- |
| **1. General Partnership Spillover** | Unwrapped or loosely scoped agent represents itself as a general agent of tokenholders, creating joint-and-several liability exposure. | Explicit **Non-Agency / Instrumental Tool Clause** + mandatory attribution to a recognized legal wrapper or multisig principal (`principalEntity`). |
| **2. Hallucinated / Ultra Vires Spend** | Prompt injection or reasoning drift causes the agent to approve off-mandate transfers or recursive M2M sub-delegations. | Hard per-transaction and rolling-window ceilings (`transactionalScope`), allowlisted contracts/selectors, and `subDelegationAllowed: false` by default. |
| **3. Oracle & State Desynchronization** | Stale price feeds, reorged RPC reads, or spoofed off-chain attestations induce mispriced execution. | Mandatory `oracleSanityBounds` (max staleness, multi-source deviation threshold) and fail-closed circuit breaker (`onOracleFailure: "HALT_AND_ESCALATE"`). |
| **4. Novelty & Trade-Secret Destruction** | Agent publishes technical invention disclosures, assay data, or chemical structures to public forums/IPFS prior to provisional patent filing. | Strict `ipAndConfidentialityGuardrails` prohibiting public egress of unfiled R&D payloads (PCT / Paris Convention / TRIPS Art. 39 compliance). |
| **5. Dispute Deadlock & Rogue Persistence** | Counterparty disputes an M2M SLA deliverable while the agent continues executing, or multi-sig signers cannot revoke quickly enough. | Pre-wired optimistic pause (`emergencyRevocationSigners`, `autoExpireTimestamp`) and deterministic arbitration venue (e.g., Kleros Court / LexDAO Dispute Kit) with timeout fallback. |

---

## 2. Dual-Layer Ricardian Binding

A compliant Bounded Agent Mandate operates across two synchronized layers:

1. **Ricardian Prose Layer (Off-Chain Legal Engineering):** Defines the delegating principal (e.g., Wyoming DUNA, Marshall Islands DAO LLC, Cayman Foundation, Swiss Association, or designated Multisig Committee), explicitly characterizes the AI agent as an **automated software instrument without independent legal personality**, disclaims general partnership formation among tokenholders, and establishes choice-of-forum / decentralized arbitration rules.
2. **Deterministic Policy Schema (Machine-Readable & EIP-712 Signable):** Encodes all operational limits in canonical JSON, hashed via `keccak256` (`mandateSchemaHash`) and signed off-chain or anchored on-chain alongside the agent's dedicated zero-authority or Zodiac-scoped delegate address (`agentDelegateAddress`).

---

## 3. Core Operational Invariants

1. **Segregated Delegate Key:** The AI agent MUST operate exclusively through an isolated delegate address (`agentDelegateAddress`) distinct from treasury ownership keys.
2. **Default Fail-Closed Semantics:** Any missing parameter, schema validation error, RPC/oracle anomaly, or counterparty jurisdiction mismatch MUST halt automated execution and trigger a `HUMAN_IN_THE_LOOP` escalation event.
3. **Zero Implicit Sub-Delegation:** An autonomous agent MUST NOT spawn or fund secondary external agents with signing or spending authority unless `subDelegationPolicy.permitted` is explicitly `true` and bounded by a strict fraction of the parent budget.
4. **IP & Pre-Filing Embargo:** Whenever `ipAndConfidentialityGuardrails.noveltyPreservationMode` is active (mandatory for DeSci and R&D working groups), the agent is barred from transmitting technical payloads to unencrypted public networks, public LLM training endpoints, or public repositories without an attached cryptographic human sign-off (`hitlAttestationRequired: true`).

---

## 4. Normative JSON Schema (`BoundedAgentMandate.v1`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://schemas.lexnode.org/v1/bounded-agent-mandate.schema.json",
  "title": "BoundedAgentMandate",
  "description": "Ricardian-aligned operational envelope defining fiduciary limits, transactional scope, IP guardrails, and human-in-the-loop triggers for an autonomous AI agent acting on behalf of a DAO or DAO legal wrapper.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schemaVersion",
    "mandateId",
    "ricardianAnchor",
    "principalEntity",
    "agentIdentity",
    "fiduciaryAndLiabilityBounds",
    "transactionalScope",
    "ipAndConfidentialityGuardrails",
    "humanInTheLoopTriggers",
    "oracleAndLivenessControls",
    "disputeAndRevocation"
  ],
  "properties": {
    "schemaVersion": {
      "type": "string",
      "const": "1.0.0"
    },
    "mandateId": {
      "type": "string",
      "pattern": "^BAM-[A-Z0-9_-]{4,64}$",
      "description": "Deterministic human-auditable mandate identifier."
    },
    "ricardianAnchor": {
      "type": "object",
      "additionalProperties": false,
      "required": ["governingProseUri", "governingProseKeccak256", "effectiveFromUtc", "expiresAtUtc"],
      "properties": {
        "governingProseUri": {
          "type": "string",
          "format": "uri",
          "description": "Content-addressed URI (e.g., ipfs:// or ar://) pointing to the human-readable Ricardian mandate."
        },
        "governingProseKeccak256": {
          "type": "string",
          "pattern": "^0x[a-fA-F0-9]{64}$"
        },
        "daoUriReference": {
          "type": "string",
          "format": "uri",
          "description": "Optional EIP-4824 daoURI endpoint publishing active DAO mandates."
        },
        "effectiveFromUtc": {
          "type": "string",
          "format": "date-time"
        },
        "expiresAtUtc": {
          "type": "string",
          "format": "date-time",
          "description": "Mandatory hard sunset timestamp; auto-renewal without human re-signature is prohibited."
        }
      }
    },
    "principalEntity": {
      "type": "object",
      "additionalProperties": false,
      "required": ["daoName", "legalWrapperType", "authorizingProposalId", "treasuryOrSafeAddress", "chainId"],
      "properties": {
        "daoName": { "type": "string", "minLength": 2 },
        "legalWrapperType": {
          "type": "string",
          "enum": [
            "WYOMING_DUNA",
            "WYOMING_DAO_LLC",
            "MARSHALL_ISLANDS_DAO_LLC",
            "CAYMAN_FOUNDATION_COMPANY",
            "SWISS_VEREIN",
            "PANAMA_FOUNDATION",
            "UNWRAPPED_MULTISIG_COMMITTEE_LIMITED"
          ]
        },
        "jurisdictionIso": {
          "type": "string",
          "pattern": "^[A-Z]{2}(-[A-Z0-9]{1,3})?$"
        },
        "authorizingProposalId": {
          "type": "string",
          "description": "On-chain governor tx hash or Snapshot proposal hash authorizing this mandate."
        },
        "treasuryOrSafeAddress": {
          "type": "string",
          "pattern": "^0x[a-fA-F0-9]{40}$"
        },
        "chainId": {
          "type": "integer",
          "minimum": 1
        }
      }
    },
    "agentIdentity": {
      "type": "object",
      "additionalProperties": false,
      "required": ["agentHandle", "agentDelegateAddress", "modelProvenancePolicy", "executionEnvironment"],
      "properties": {
        "agentHandle": { "type": "string", "minLength": 2 },
        "agentDelegateAddress": {
          "type": "string",
          "pattern": "^0x[a-fA-F0-9]{40}$",
          "description": "Segregated Ethereum address controlled by the agent runtime (never a shared treasury owner key)."
        },
        "zodiacRolesModifierAddress": {
          "type": "string",
          "pattern": "^0x[a-fA-F0-9]{40}$"
        },
        "modelProvenancePolicy": {
          "type": "object",
          "additionalProperties": false,
          "required": ["zeroDataRetentionRequired", "allowedModelFamilies"],
          "properties": {
            "zeroDataRetentionRequired": { "type": "boolean" },
            "allowedModelFamilies": {
              "type": "array",
              "minItems": 1,
              "items": { "type": "string" }
            }
          }
        },
        "executionEnvironment": {
          "type": "string",
          "enum": ["LOCAL_AIRGAPPED_WORKSTATION", "TEE_ATTESTED_ENCLAVE", "MANAGED_VPC_RUNNER"]
        }
      }
    },
    "fiduciaryAndLiabilityBounds": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "legalCharacterization",
        "generalPartnershipDisclaimer",
        "prohibitedActions",
        "subDelegationAllowed"
      ],
      "properties": {
        "legalCharacterization": {
          "type": "string",
          "const": "INSTRUMENTAL_SOFTWARE_TOOL_WITHOUT_LEGAL_PERSONALITY"
        },
        "generalPartnershipDisclaimer": {
          "type": "boolean",
          "const": true,
          "description": "Asserts that agent actions cannot bind individual tokenholders personally or imply partnership intent."
        },
        "subDelegationAllowed": {
          "type": "boolean"
        },
        "prohibitedActions": {
          "type": "array",
          "minItems": 1,
          "uniqueItems": true,
          "items": {
            "type": "string",
            "enum": [
              "EXECUTE_EQUITY_OR_TOKEN_ISSUANCE",
              "BIND_INDIVIDUAL_TOKENHOLDERS",
              "ISSUE_FORMAL_LEGAL_OPINION",
              "WAIVE_INTELLECTUAL_PROPERTY_RIGHTS",
              "PUBLISH_UNFILED_PATENTABLE_DISCLOSURE",
              "INTERACT_WITH_SANCTIONED_ADDRESSES",
              "MODIFY_OWN_MANDATE_OR_ALLOWLIST",
              "BORROW_OR_LEVERAGE_TREASURY_ASSETS"
            ]
          }
        }
      }
    },
    "transactionalScope": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "executionMode",
        "denominationAsset",
        "maxPerTransactionAmount",
        "maxRolling24hAmount",
        "maxCumulativeMandateAmount",
        "allowedTargetContracts",
        "allowedFunctionSelectors"
      ],
      "properties": {
        "executionMode": {
          "type": "string",
          "enum": [
            "READ_AND_STAGE_ONLY",
            "OFFCHAIN_EIP712_ATTESTATION_ONLY",
            "ZODIAC_SCOPED_ONCHAIN_EXECUTION"
          ]
        },
        "denominationAsset": {
          "type": "string",
          "description": "Canonical settlement asset symbol or ERC-20 address (e.g., USDC)."
        },
        "maxPerTransactionAmount": {
          "type": "number",
          "minimum": 0
        },
        "maxRolling24hAmount": {
          "type": "number",
          "minimum": 0
        },
        "maxCumulativeMandateAmount": {
          "type": "number",
          "minimum": 0
        },
        "allowedTargetContracts": {
          "type": "array",
          "items": {
            "type": "string",
            "pattern": "^0x[a-fA-F0-9]{40}$"
          }
        },
        "allowedFunctionSelectors": {
          "type": "array",
          "items": {
            "type": "string",
            "pattern": "^0x[a-fA-F0-9]{8}$"
          }
        },
        "m2mSlaRequirements": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "requireEscrowOrMilestoneRelease": { "type": "boolean" },
            "requireDeterministicAcceptanceHash": { "type": "boolean" },
            "maxCounterpartySettlementLatencySeconds": { "type": "integer", "minimum": 60 }
          }
        }
      }
    },
    "ipAndConfidentialityGuardrails": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "noveltyPreservationMode",
        "preFilingPublicEgressBlocked",
        "defaultWorkProductLicenseOrAssignment"
      ],
      "properties": {
        "noveltyPreservationMode": {
          "type": "boolean",
          "description": "Enforces PCT/TRIPS pre-filing embargo on inventive technical disclosures."
        },
        "preFilingPublicEgressBlocked": {
          "type": "boolean"
        },
        "restrictedDataCategories": {
          "type": "array",
          "items": {
            "type": "string",
            "enum": [
              "UNFILED_PATENT_CLAIMS_OR_MOLECULAR_STRUCTURES",
              "CONFIDENTIAL_CLINICAL_OR_ASSAY_DATA",
              "COUNTERPARTY_PII_OR_KYC_RECORDS",
              "PRIVATE_TREASURY_NEGOTIATION_TERMS"
            ]
          }
        },
        "defaultWorkProductLicenseOrAssignment": {
          "type": "string",
          "enum": [
            "ASSIGN_TO_DAO_LEGAL_WRAPPER",
            "CC_BY_4_0_PUBLIC_GOOD",
            "MIT_OR_APACHE_2_0_OPEN_SOURCE",
            "PROPRIETARY_ESCROWED_IP_NFT"
          ]
        }
      }
    },
    "humanInTheLoopTriggers": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "escalationThresholdAmount",
        "mandatoryHumanSignoffEvents",
        "quorumApproversRequired",
        "escalationSlaHours",
        "timeoutDefaultAction"
      ],
      "properties": {
        "escalationThresholdAmount": {
          "type": "number",
          "minimum": 0,
          "description": "Any transaction or commitment >= this value pauses for explicit human co-signature."
        },
        "mandatoryHumanSignoffEvents": {
          "type": "array",
          "minItems": 1,
          "uniqueItems": true,
          "items": {
            "type": "string",
            "enum": [
              "EXTERNAL_PUBLIC_POST_OR_PROPOSAL_SUBMISSION",
              "NEW_COUNTERPARTY_NOT_IN_ALLOWLIST",
              "CROSS_BORDER_IP_ASSIGNMENT_OR_LICENSING",
              "ORACLE_DEVIATION_OR_STALE_FEED",
              "AMBIGUOUS_CONTRACTUAL_CLAUSE_CONFIDENCE_BELOW_THRESHOLD",
              "DISPUTE_OR_ARBITRATION_INITIATION"
            ]
          }
        },
        "quorumApproversRequired": {
          "type": "integer",
          "minimum": 1
        },
        "escalationSlaHours": {
          "type": "integer",
          "minimum": 1
        },
        "timeoutDefaultAction": {
          "type": "string",
          "const": "ABORT_AND_REVERT_STAGED_ACTION"
        }
      }
    },
    "oracleAndLivenessControls": {
      "type": "object",
      "additionalProperties": false,
      "required": ["maxOracleStalenessSeconds", "maxCrossFeedDeviationBps", "onOracleFailure"],
      "properties": {
        "maxOracleStalenessSeconds": {
          "type": "integer",
          "minimum": 1,
          "maximum": 86400
        },
        "maxCrossFeedDeviationBps": {
          "type": "integer",
          "minimum": 1,
          "maximum": 1000
        },
        "onOracleFailure": {
          "type": "string",
          "const": "HALT_AND_ESCALATE"
        }
      }
    },
    "disputeAndRevocation": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "emergencyRevocationSigners",
        "unilateralPauseEnabled",
        "arbitrationForum",
        "deadlockFallbackMechanism"
      ],
      "properties": {
        "emergencyRevocationSigners": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "string",
            "pattern": "^0x[a-fA-F0-9]{40}$"
          }
        },
        "unilateralPauseEnabled": {
          "type": "boolean",
          "const": true,
          "description": "Any single emergency signer may pause agent execution immediately (1-of-N circuit breaker)."
        },
        "arbitrationForum": {
          "type": "string",
          "enum": [
            "KLEROS_GENERAL_OR_TECHNICAL_COURT",
            "LEXDAO_ARBITRATION_DISPUTE_KIT",
            "ICC_EXPEDITED_ARBITRATION",
            "DAO_SUPREME_GUARDIAN_COUNCIL"
          ]
        },
        "deadlockFallbackMechanism": {
          "type": "string",
          "description": "Deterministic escrow return or timelocked unwind if arbitration fails to reach quorum within N days."
        }
      }
    }
  }
}
```

---

## 5. Reference Implementation Instance (DeSci Grant & Prior-Art Screening Agent)

The example below illustrates a tightly bounded mandate (`READ_AND_STAGE_ONLY` / zero autonomous spend) for an AI research & red-teaming node auditing DeSci research proposals while preserving PCT/TRIPS patent novelty:

```json
{
  "schemaVersion": "1.0.0",
  "mandateId": "BAM-DESCI-PRIORART-2027-001",
  "ricardianAnchor": {
    "governingProseUri": "ipfs://bafybeigdyrzt5sfp7udm7hu76uh7y26nf3efuylqabf3oclgtqy55fbzdi",
    "governingProseKeccak256": "0x8c1b2e4f9a3d5c7e1b0a9f8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c3b2a19080706",
    "daoUriReference": "https://example-desci-dao.org/daouri.json",
    "effectiveFromUtc": "2027-01-01T00:00:00Z",
    "expiresAtUtc": "2027-06-30T00:00:00Z"
  },
  "principalEntity": {
    "daoName": "BioCommons Research Collective",
    "legalWrapperType": "SWISS_VEREIN",
    "jurisdictionIso": "CH",
    "authorizingProposalId": "snapshot:0x4f91c2a7e8b10394a5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f701",
    "treasuryOrSafeAddress": "0x1111111111111111111111111111111111111111",
    "chainId": 1
  },
  "agentIdentity": {
    "agentHandle": "lexnode-priorart-auditor-01",
    "agentDelegateAddress": "0x2222222222222222222222222222222222222222",
    "modelProvenancePolicy": {
      "zeroDataRetentionRequired": true,
      "allowedModelFamilies": ["enterprise-zdr-llm-v1"]
    },
    "executionEnvironment": "LOCAL_AIRGAPPED_WORKSTATION"
  },
  "fiduciaryAndLiabilityBounds": {
    "legalCharacterization": "INSTRUMENTAL_SOFTWARE_TOOL_WITHOUT_LEGAL_PERSONALITY",
    "generalPartnershipDisclaimer": true,
    "subDelegationAllowed": false,
    "prohibitedActions": [
      "EXECUTE_EQUITY_OR_TOKEN_ISSUANCE",
      "BIND_INDIVIDUAL_TOKENHOLDERS",
      "ISSUE_FORMAL_LEGAL_OPINION",
      "WAIVE_INTELLECTUAL_PROPERTY_RIGHTS",
      "PUBLISH_UNFILED_PATENTABLE_DISCLOSURE",
      "INTERACT_WITH_SANCTIONED_ADDRESSES",
      "MODIFY_OWN_MANDATE_OR_ALLOWLIST",
      "BORROW_OR_LEVERAGE_TREASURY_ASSETS"
    ]
  },
  "transactionalScope": {
    "executionMode": "OFFCHAIN_EIP712_ATTESTATION_ONLY",
    "denominationAsset": "USDC",
    "maxPerTransactionAmount": 0,
    "maxRolling24hAmount": 0,
    "maxCumulativeMandateAmount": 0,
    "allowedTargetContracts": [],
    "allowedFunctionSelectors": [],
    "m2mSlaRequirements": {
      "requireEscrowOrMilestoneRelease": true,
      "requireDeterministicAcceptanceHash": true,
      "maxCounterpartySettlementLatencySeconds": 3600
    }
  },
  "ipAndConfidentialityGuardrails": {
    "noveltyPreservationMode": true,
    "preFilingPublicEgressBlocked": true,
    "restrictedDataCategories": [
      "UNFILED_PATENT_CLAIMS_OR_MOLECULAR_STRUCTURES",
      "CONFIDENTIAL_CLINICAL_OR_ASSAY_DATA",
      "PRIVATE_TREASURY_NEGOTIATION_TERMS"
    ],
    "defaultWorkProductLicenseOrAssignment": "ASSIGN_TO_DAO_LEGAL_WRAPPER"
  },
  "humanInTheLoopTriggers": {
    "escalationThresholdAmount": 0,
    "mandatoryHumanSignoffEvents": [
      "EXTERNAL_PUBLIC_POST_OR_PROPOSAL_SUBMISSION",
      "NEW_COUNTERPARTY_NOT_IN_ALLOWLIST",
      "CROSS_BORDER_IP_ASSIGNMENT_OR_LICENSING",
      "ORACLE_DEVIATION_OR_STALE_FEED",
      "AMBIGUOUS_CONTRACTUAL_CLAUSE_CONFIDENCE_BELOW_THRESHOLD",
      "DISPUTE_OR_ARBITRATION_INITIATION"
    ],
    "quorumApproversRequired": 2,
    "escalationSlaHours": 48,
    "timeoutDefaultAction": "ABORT_AND_REVERT_STAGED_ACTION"
  },
  "oracleAndLivenessControls": {
    "maxOracleStalenessSeconds": 900,
    "maxCrossFeedDeviationBps": 100,
    "onOracleFailure": "HALT_AND_ESCALATE"
  },
  "disputeAndRevocation": {
    "emergencyRevocationSigners": [
      "0x3333333333333333333333333333333333333333",
      "0x4444444444444444444444444444444444444444"
    ],
    "unilateralPauseEnabled": true,
    "arbitrationForum": "KLEROS_GENERAL_OR_TECHNICAL_COURT",
    "deadlockFallbackMechanism": "Automatic mandate freeze and return of escrowed bounty funds to Principal Safe after 21 calendar days without arbitral ruling."
  }
}
```

---

## 6. Contractual Stress-Test Checklist for Implementing DAOs

Before activating any autonomous or semi-autonomous agent under `BoundedAgentMandate.v1`, DAO governance engineers should verify:

1. **Cryptographic Parity:** Does the on-chain Zodiac Roles Modifier (or session-key smart account policy) enforce the exact `allowedTargetContracts`, `allowedFunctionSelectors`, and `maxPerTransactionAmount` declared in the JSON payload?
2. **Sunset Discipline:** Is `expiresAtUtc` set to `<= 180 days`, forcing periodic governance review rather than perpetual silent authority?
3. **Zero-Data-Retention (ZDR) Inference:** Where `noveltyPreservationMode: true`, does the inference endpoint contractually guarantee zero training/logging of submitted prompts so third-party API transmission does not constitute a novelty-destroying public disclosure under PCT/EPC/35 U.S.C. § 102?
4. **Deadlock Escape Hatch:** If the chosen decentralized arbitration court experiences low juror participation or fork/liveness failure, does `deadlockFallbackMechanism` deterministically unwind locked funds back to `treasuryOrSafeAddress` after a fixed timelock?

---

> Prepared via Project LexNode (AI-Assisted Legal Engineering Pipeline, human-validated by Senior International Counsel - OAB/SP). For governance analysis and technical specification purposes; does not constitute formal local legal representation outside Brazil.
