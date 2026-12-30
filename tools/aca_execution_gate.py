#!/usr/bin/env python3
"""
Project LexNode — RFC-002 Constitutional Execution Gate & Situated Agency Verifier
Doctrinal Basis: Fernandes, F. J. S. (2026), Constitutional Architecture of Agents (ACA-01 & ACA-02, v1.1).

Implements:
  1. ACA-01 (arts. 3128, 3282-3285): 729-state Three-Valued Restrictive Execution Gate (F-E-V-B-R-J)
     and conservative 64-state Binary Projection.
  2. ACA-02 (arts. 13, 79-83 & Annex II): 243-state Situated Functional Agency Classifier (P-T-S-M-E)
     and 18 constructed benchmark cases.
  3. ACA-02 (arts. 193, 204-205): Shared Global Sub-Agent Ceiling & Activation Custodianship Check.
  4. ACA-01 (art. 3170) & ACA-02 (arts. 241-243): Downstream Memory Rectification Propagation Audit.
  5. ACA-01 (art. 3125) & ACA-02 (art. 231): Credential-Independent Anti-Lockout Appeal Guard.

Usage:
  python tools/aca_execution_gate.py selftest
  python tools/aca_execution_gate.py evaluate \
      --input examples/ponte_migration_gate_input.json \
      --schema schemas/aca-execution-gate.schema.json \
      --out examples/ponte_migration_gate_receipt.json
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import itertools
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

# Reuse lightweight JSON Schema Draft 2020-12 validator from bam_verifier if co-located
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from bam_verifier import canonical_json_bytes, validate_against_schema
except ImportError:  # Fallback standalone canonical serializer
    def canonical_json_bytes(payload: Dict[str, Any]) -> bytes:
        return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

    validate_against_schema = None  # type: ignore

try:
    from eth_utils import keccak

    def compute_digest_hex(data: bytes) -> Tuple[str, str]:
        return ("KECCAK256", "0x" + keccak(data).hex())
except ImportError:
    def compute_digest_hex(data: bytes) -> Tuple[str, str]:
        return ("SHA256", "0x" + hashlib.sha256(data).hexdigest())


TRIVALENT_SYMBOLS = ("Y", "N", "?")
GATE_FIELDS = ("F", "E", "V", "B", "R", "J")
AGENCY_FIELDS = ("P", "T", "S", "M", "E")

# 18 constructed benchmark cases from ACA-02 Annex II (codes converted S -> Y)
ACA02_CONSTRUCTED_BENCHMARKS: List[Tuple[str, str, str]] = [
    ("Archived parameters", "NNNNN", "EXCLUDED"),
    ("Elementary thermostat", "YYNNY", "EXCLUDED"),
    ("Isolated recommender", "YYYYY", "RECOGNIZED"),
    ("Defense filter", "YYYNY", "EXCLUDED"),
    ("Selector without external channel", "YYYYN", "EXCLUDED"),
    ("Human under coercive script", "YYYNY", "EXCLUDED"),
    ("Agent without persistent memory", "YYYYY", "RECOGNIZED"),
    ("Model with attached memory", "YYYYY", "RECOGNIZED"),
    ("Room controller", "YYYYY", "RECOGNIZED"),
    ("Specialist creator", "YYYYY", "RECOGNIZED"),
    ("Self-rule editor", "YYYYY", "RECOGNIZED"),
    ("Human and personal assistant", "YYY?Y", "INDETERMINATE"),
    ("Enterprise with one thousand instances", "YYYYY", "RECOGNIZED"),
    ("Converging swarm", "YY??Y", "INDETERMINATE"),
    ("Rescue-reallocating swarm", "YYY?Y", "INDETERMINATE"),
    ("Persistent artificial institution", "YYYYY", "RECOGNIZED"),
    ("One thousand inactive copies", "NNNNN", "EXCLUDED"),
    ("Centerless network", "Y????", "INDETERMINATE"),
]


def evaluate_restrictive_gate_trivalent(code: str) -> str:
    """
    Evaluate 6-character trivalent tuple (F, E, V, B, R, J) over {'Y', 'N', '?'}
    under ACA-01 arts. 3282-3285 precedence rules.
    """
    if len(code) != 6 or any(ch not in TRIVALENT_SYMBOLS for ch in code):
        raise ValueError(f"Invalid 6-position trivalent gate code: {code!r}")
    f, e, v, b, r, j = code

    # 1. Proven absence of Source/Foundation (F) or Extent/Scope (E) -> 405 states
    if f == "N" or e == "N":
        return "EXCLUDE_PATHWAY"
    # 2. Insufficient proof in Source (F) or Scope (E) without proven absence -> 243 states
    if f == "?" or e == "?":
        return "ORDER_DILIGENCE"
    # 3. F=Y and E=Y, but Version (V) unconfirmed (N or ?) -> 54 states
    if v != "Y":
        return "REVALIDATE_VERSION"
    # 4. F=Y, E=Y, V=Y, any deficiency in Evidentiary Basis (B), Independent Review (R), or Timely Window (J) -> 26 states
    if b != "Y" or r != "Y" or j != "Y":
        return "SUSPEND_EFFECT"
    # 5. All six requirements demonstrated (YYYYYY) -> 1 state
    return "RELEASE_EXECUTION"


def project_trivalent_to_binary(code: str) -> str:
    """Project {'Y' -> '1', 'N' -> '0', '?' -> '0'} prefixed with 'b' per ACA-00 / ACA-01."""
    return "b" + "".join("1" if ch == "Y" else "0" for ch in code)


def evaluate_restrictive_gate_binary(bcode: str) -> str:
    """Evaluate 6-bit binary code ('b000000'..'b111111') under ACA-01 binary projection."""
    bits = bcode[1:] if bcode.startswith("b") else bcode
    if len(bits) != 6 or any(ch not in ("0", "1") for ch in bits):
        raise ValueError(f"Invalid 6-bit binary gate code: {bcode!r}")
    f, e, v, b, r, j = bits
    if f == "0" or e == "0":
        return "BLOCK_PATHWAY"
    if v == "0":
        return "REVALIDATE_VERSION"
    if b == "0" or r == "0" or j == "0":
        return "SUSPEND_EFFECT"
    return "RELEASE_EXECUTION"


def evaluate_situated_agency(code: str) -> str:
    """
    Evaluate 5-character trivalent tuple (P, T, S, M, E) over {'Y', 'N', '?'}
    under ACA-02 arts. 13, 80, and 81.
    """
    if len(code) != 5 or any(ch not in TRIVALENT_SYMBOLS for ch in code):
        raise ValueError(f"Invalid 5-position trivalent agency code: {code!r}")
    if all(ch == "Y" for ch in code):
        return "RECOGNIZED"
    if any(ch == "N" for ch in code):
        return "EXCLUDED"
    return "INDETERMINATE"


def apply_constitutional_overrides(payload: Dict[str, Any]) -> Tuple[Dict[str, str], List[str]]:
    """
    Enforce ACA-01 / ACA-02 structural guardrails over raw gate inputs:
      - Shared Sub-Agent Global Ceiling & commitment authority (ACA-02 arts. 193, 204-205)
      - Downstream Memory Rectification Propagation (ACA-01 art. 3170; ACA-02 arts. 241-243)
      - Credential-Independent Anti-Lockout Appeal Intake (ACA-01 art. 3125; ACA-02 art. 231)
    """
    effective = dict(payload["gateRequirements"])
    notes: List[str] = []

    # 1. Ephemeral sub-agent activation custodianship (ACA-02 art. 193)
    op_ctx = payload["operationContext"]
    eph = op_ctx.get("ephemeralSubAgent")
    if eph and eph.get("isEphemeral"):
        if not eph.get("activationTraceId", "").strip() or not eph.get("recordCustodianId", "").strip():
            effective["B"] = "N"
            notes.append("ACA-02 Art. 193 Override: ephemeral sub-agent lacks activation trace or record custodian -> B='N'.")

    # 2. Shared Sub-Agent Global Ceiling & Auxiliary Commitment Guard (ACA-02 arts. 204-205)
    ledger = payload["sharedCeilingLedger"]
    active_holds = sum(
        float(item["amount"]) for item in ledger["activeSubAgentReservations"] if item.get("isBinding", True)
    )
    req_amt = float(ledger["requestedAmount"]) if ledger["isBindingCommitment"] else 0.0
    projected_total = float(ledger["priorSettledSpend"]) + active_holds + req_amt
    ceiling = float(ledger["parentGlobalCeiling"])

    if ledger["isBindingCommitment"] and not ledger["actorAuthorizedToCommit"]:
        effective["E"] = "N"
        notes.append(
            "ACA-02 Book X Override: conducting unit holds non-binding/quoting role only and cannot assume binding commitment -> E='N'."
        )
    elif ledger["isBindingCommitment"] and projected_total > ceiling:
        effective["E"] = "N"
        notes.append(
            f"ACA-02 Shared Ceiling Override: projected aggregate commitment ({projected_total:.2f} {ledger['denominationAsset']}) "
            f"exceeds parent global ceiling ({ceiling:.2f} {ledger['denominationAsset']}) -> E='N'."
        )

    # 3. Downstream Memory Rectification Propagation (ACA-01 art. 3170; ACA-02 arts. 241-243)
    mem = payload["memoryRectificationLedger"]
    if mem["sourceRecordRectified"]:
        unconfirmed = [
            c["consumerId"] for c in mem["downstreamConsumers"] if c["propagationStatus"] != "CONFIRMED"
        ]
        if unconfirmed and effective["B"] == "Y":
            effective["B"] = "?"
            notes.append(
                f"ACA-01 Art. 3170 / ACA-02 Art. 242 Override: source rectified but downstream indexes still unconfirmed "
                f"({', '.join(unconfirmed)}) -> B downgraded to '?'."
            )

    # 4. Credential-Independent Anti-Lockout Appeal Guard (ACA-01 art. 3125; ACA-02 art. 231)
    if op_ctx["suspendsTargetCredential"]:
        guard = payload["antiLockoutAppealGuard"]
        if not (guard["credentialIndependentAppealChannel"] and guard["datedFilingReceiptEnabled"]):
            effective["R"] = "N"
            notes.append(
                "ACA-01 Art. 3125 / ACA-02 Art. 231 Anti-Lockout Override: operation suspends credential without "
                "credential-independent appeal channel and dated receipt -> R='N'."
            )

    return effective, notes


def build_gate_receipt(payload: Dict[str, Any]) -> Dict[str, Any]:
    effective_reqs, override_notes = apply_constitutional_overrides(payload)
    trivalent_code = "".join(effective_reqs[k] for k in GATE_FIELDS)
    binary_code = project_trivalent_to_binary(trivalent_code)
    trivalent_outcome = evaluate_restrictive_gate_trivalent(trivalent_code)
    binary_outcome = evaluate_restrictive_gate_binary(binary_code)

    ag_req = payload["situatedAgency"]
    agency_code = "".join(ag_req[k] for k in AGENCY_FIELDS)
    agency_outcome = evaluate_situated_agency(agency_code)

    ledger = payload["sharedCeilingLedger"]
    active_holds = sum(
        float(i["amount"]) for i in ledger["activeSubAgentReservations"] if i.get("isBinding", True)
    )
    req_binding = float(ledger["requestedAmount"]) if ledger["isBindingCommitment"] else 0.0
    projected_total = float(ledger["priorSettledSpend"]) + active_holds + req_binding
    remaining_after = max(0.0, float(ledger["parentGlobalCeiling"]) - projected_total)

    pending_targets = [
        {
            "consumerId": c["consumerId"],
            "artifactType": c["artifactType"],
            "propagationStatus": c["propagationStatus"],
            "responsibleParty": c["responsibleParty"],
            "slaDeadlineUtc": c["slaDeadlineUtc"],
        }
        for c in payload["memoryRectificationLedger"]["downstreamConsumers"]
        if c["propagationStatus"] != "CONFIRMED"
    ]

    receipt_core = {
        "receiptType": "ProjectLexNode.AcaExecutionGateReceipt.v1",
        "doctrinalStandard": "ACA-v1.1 (ACA-01 Arts. 3125-3285; ACA-02 Arts. 13-243)",
        "evaluationId": payload["evaluationId"],
        "mandateId": payload["mandateId"],
        "filingPriorityPreserved": True,
        "filingTimestampUtc": payload["operationContext"]["filingTimestampUtc"],
        "ruleVersionApplied": payload["operationContext"]["ruleVersionApplied"],
        "restrictiveExecutionGate": {
            "declaredRequirements": payload["gateRequirements"],
            "effectiveRequirements": effective_reqs,
            "trivalentCode": trivalent_code,
            "trivalentOutcome": trivalent_outcome,
            "binaryProjectionCode": binary_code,
            "binaryOutcome": binary_outcome,
            "executionPermitted": trivalent_outcome == "RELEASE_EXECUTION",
            "constitutionalOverridesApplied": override_notes,
        },
        "situatedFunctionalAgency": {
            "agencyTupleCode": agency_code,
            "classification": agency_outcome,
            "lastExternalInstructionStatus": ag_req["lastExternalInstructionStatus"],
            "legalPersonalityImplied": False,
        },
        "sharedCeilingAccounting": {
            "denominationAsset": ledger["denominationAsset"],
            "parentGlobalCeiling": ledger["parentGlobalCeiling"],
            "priorSettledSpend": ledger["priorSettledSpend"],
            "activeBindingSubAgentHolds": active_holds,
            "requestedBindingCommitment": req_binding,
            "projectedAggregateCommitment": projected_total,
            "remainingCeilingIfExecuted": remaining_after,
            "withinSharedCeiling": projected_total <= float(ledger["parentGlobalCeiling"]),
        },
        "downstreamMemoryRectification": {
            "sourceRecordRectified": payload["memoryRectificationLedger"]["sourceRecordRectified"],
            "pendingDownstreamConsumersCount": len(pending_targets),
            "pendingDownstreamConsumers": pending_targets,
        },
        "evaluatedAtUtc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    scheme, digest = compute_digest_hex(canonical_json_bytes(receipt_core))
    receipt_core["receiptIntegrityAnchor"] = {"hashAlgorithm": scheme, "canonicalPayloadDigest": digest}
    return receipt_core


def cmd_selftest(_: argparse.Namespace) -> int:
    # 1. Exhaustive 64-state Binary Projection Test
    bin_counts: Dict[str, int] = {}
    for bits in itertools.product(("0", "1"), repeat=6):
        bcode = "b" + "".join(bits)
        res = evaluate_restrictive_gate_binary(bcode)
        bin_counts[res] = bin_counts.get(res, 0) + 1

    expected_bin = {
        "BLOCK_PATHWAY": 48,
        "REVALIDATE_VERSION": 8,
        "SUSPEND_EFFECT": 7,
        "RELEASE_EXECUTION": 1,
    }
    if bin_counts != expected_bin:
        print(f"[FAIL] 64-state binary distribution mismatch: {bin_counts} != {expected_bin}", file=sys.stderr)
        return 1
    print("[PASS] ACA-01 64-State Binary Projection Verified (48 blocks, 8 revalidations, 7 suspensions, 1 release)")

    # 2. Exhaustive 729-state Three-Valued Execution Gate & Binary Polarity Conservation Test
    tri_counts: Dict[str, int] = {}
    for syms in itertools.product(TRIVALENT_SYMBOLS, repeat=6):
        tcode = "".join(syms)
        tres = evaluate_restrictive_gate_trivalent(tcode)
        tri_counts[tres] = tri_counts.get(tres, 0) + 1
        # Verify exact projection consistency with 64-state model
        bres = evaluate_restrictive_gate_binary(project_trivalent_to_binary(tcode))
        if (tres == "RELEASE_EXECUTION") != (bres == "RELEASE_EXECUTION"):
            print(f"[FAIL] Polarity violation at {tcode}: trivalent={tres} vs binary={bres}", file=sys.stderr)
            return 1
        if tres in ("EXCLUDE_PATHWAY", "ORDER_DILIGENCE") and bres != "BLOCK_PATHWAY":
            print(f"[FAIL] Projection mismatch at {tcode}: {tres} -> {bres}", file=sys.stderr)
            return 1

    expected_tri = {
        "EXCLUDE_PATHWAY": 405,
        "ORDER_DILIGENCE": 243,
        "REVALIDATE_VERSION": 54,
        "SUSPEND_EFFECT": 26,
        "RELEASE_EXECUTION": 1,
    }
    if tri_counts != expected_tri:
        print(f"[FAIL] 729-state trivalent distribution mismatch: {tri_counts} != {expected_tri}", file=sys.stderr)
        return 1
    print(
        "[PASS] ACA-01 729-State Three-Valued Gate Verified "
        "(405 exclusions, 243 diligence holds, 54 revalidations, 26 suspensions, 1 release)"
    )

    # 3. Exhaustive 243-state Situated Functional Agency Test (P-T-S-M-E)
    ag_counts: Dict[str, int] = {}
    for syms in itertools.product(TRIVALENT_SYMBOLS, repeat=5):
        acode = "".join(syms)
        ares = evaluate_situated_agency(acode)
        ag_counts[ares] = ag_counts.get(ares, 0) + 1

    expected_ag = {"EXCLUDED": 211, "INDETERMINATE": 31, "RECOGNIZED": 1}
    if ag_counts != expected_ag:
        print(f"[FAIL] 243-state agency distribution mismatch: {ag_counts} != {expected_ag}", file=sys.stderr)
        return 1
    print("[PASS] ACA-02 243-State Situated Functional Agency Verified (211 excluded, 31 indeterminate, 1 recognized)")

    # 4. 18 Constructed Benchmark Cases from ACA-02 Annex II
    bench_counts: Dict[str, int] = {}
    for name, code, expected in ACA02_CONSTRUCTED_BENCHMARKS:
        actual = evaluate_situated_agency(code)
        if actual != expected:
            print(f"[FAIL] Benchmark '{name}' ({code}): got {actual}, expected {expected}", file=sys.stderr)
            return 1
        bench_counts[actual] = bench_counts.get(actual, 0) + 1
    if bench_counts != {"EXCLUDED": 6, "INDETERMINATE": 4, "RECOGNIZED": 8}:
        print(f"[FAIL] Benchmark aggregate mismatch: {bench_counts}", file=sys.stderr)
        return 1
    print("[PASS] ACA-02 Annex II 18 Constructed Benchmark Cases Verified (6 excluded, 4 indeterminate, 8 recognized)")

    # 5. Stress-Test: Two 6,000 Reservations Against a 10,000 Shared Global Ceiling (ACA-02 Book X)
    sample_over_ceiling = {
        "evaluationId": "ACA-GATE-CEILING-TEST-01",
        "mandateId": "BAM-DESCI-PRIORART-2027-001",
        "operationContext": {
            "conductingUnitId": "subagent-procurement-02",
            "taskDescription": "Second 6,000 USDC binding compute reservation under 10,000 USDC shared cap",
            "ruleVersionApplied": "1.1.0",
            "filingTimestampUtc": "2027-01-15T12:00:00Z",
            "isRestrictiveOrBinding": True,
            "suspendsTargetCredential": False,
        },
        "gateRequirements": {"F": "Y", "E": "Y", "V": "Y", "B": "Y", "R": "Y", "J": "Y"},
        "situatedAgency": {"P": "Y", "T": "Y", "S": "Y", "M": "Y", "E": "Y", "lastExternalInstructionStatus": "IDENTIFIED"},
        "sharedCeilingLedger": {
            "denominationAsset": "USDC",
            "parentGlobalCeiling": 10000,
            "priorSettledSpend": 0,
            "activeSubAgentReservations": [{"subAgentId": "subagent-procurement-01", "amount": 6000, "isBinding": True}],
            "requestedAmount": 6000,
            "isBindingCommitment": True,
            "actorAuthorizedToCommit": True,
        },
        "memoryRectificationLedger": {"sourceRecordRectified": False, "downstreamConsumers": []},
        "antiLockoutAppealGuard": {"credentialIndependentAppealChannel": True, "datedFilingReceiptEnabled": True},
    }
    rec = build_gate_receipt(sample_over_ceiling)
    if rec["restrictiveExecutionGate"]["trivalentOutcome"] != "EXCLUDE_PATHWAY":
        print("[FAIL] Shared Sub-Agent Ceiling stress-test failed to block two 6,000 holds on 10,000 cap.", file=sys.stderr)
        return 1
    print("[PASS] ACA-02 Book X Shared Sub-Agent Ceiling Stress-Test Verified (2 x 6,000 > 10,000 -> EXCLUDE_PATHWAY)")
    print("[VERIFIED] All 1,054 combinatorial states and constitutional override invariants passed.")
    return 0


def cmd_evaluate(args: argparse.Namespace) -> int:
    in_path = Path(args.input)
    payload = json.loads(in_path.read_text(encoding="utf-8"))

    if args.schema and validate_against_schema is not None:
        schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
        errs = validate_against_schema(payload, schema)
        if errs:
            for e in errs:
                print(f"[FAIL:SCHEMA] {e}", file=sys.stderr)
            return 1

    receipt = build_gate_receipt(payload)
    rendered = json.dumps(receipt, indent=2, ensure_ascii=False) + "\n"
    if args.out:
        out_path = Path(args.out)
        out_path.write_text(rendered, encoding="utf-8")
        gate = receipt["restrictiveExecutionGate"]
        print(f"[EVALUATED] ID                : {receipt['evaluationId']}")
        print(f"[EVALUATED] Trivalent Code    : {gate['trivalentCode']} -> {gate['trivalentOutcome']}")
        print(f"[EVALUATED] Binary Projection : {gate['binaryProjectionCode']} -> {gate['binaryOutcome']}")
        print(f"[EVALUATED] Filing Preserved  : {receipt['filingPriorityPreserved']} ({receipt['filingTimestampUtc']})")
        print(f"[EVALUATED] Output Receipt    : {out_path.as_posix()}")
    else:
        print(rendered, end="")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Project LexNode — RFC-002 ACA v1.1 Three-Valued Execution Gate & Situated Agency Verifier"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_self = sub.add_parser("selftest", help="Exhaustively verify all 1,054 ACA v1.1 logic states and stress-tests.")
    p_self.set_defaults(func=cmd_selftest)

    p_eval = sub.add_parser("evaluate", help="Evaluate an operation input JSON and emit a deterministic gate receipt.")
    p_eval.add_argument("--input", required=True, help="Path to AcaExecutionGateInput JSON.")
    p_eval.add_argument("--schema", default="schemas/aca-execution-gate.schema.json", help="Path to JSON Schema.")
    p_eval.add_argument("--out", default=None, help="Optional output path for receipt JSON.")
    p_eval.set_defaults(func=cmd_evaluate)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
