#!/usr/bin/env python3
"""
Project LexNode — Bounded Agent Mandate (BoundedAgentMandate.v1)
Ricardian Hash Anchor, Contractual Invariant Stress-Tester & EIP-712 Verifier/Signer.

Usage (Public Key-Free Verification):
  python tools/bam_verifier.py verify \
      --bundle examples/desci_priorart_mandate.signed.json \
      --prose examples/desci_priorart_mandate_prose.md \
      --schema schemas/bounded-agent-mandate.schema.json

Usage (Authorized Segregated-Key Signing):
  python tools/bam_verifier.py sign \
      --mandate examples/desci_priorart_mandate.json \
      --prose examples/desci_priorart_mandate_prose.md \
      --schema schemas/bounded-agent-mandate.schema.json \
      --out examples/desci_priorart_mandate.signed.json \
      --env-file /path/to/isolated/.env

Security Invariant:
  Private keys are read strictly from AGENT_PRIVATE_KEY in memory during `sign`,
  never echoed to stdout/stderr, and never written to output bundles.
"""

from __future__ import annotations

import argparse
import copy
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List
from urllib.parse import urlparse

from eth_account import Account
from eth_account.messages import encode_typed_data
from eth_utils import keccak, to_checksum_address


EIP712_DOMAIN_NAME = "ProjectLexNode.BoundedAgentMandate"
EIP712_DOMAIN_VERSION = "1"
MAX_SUNSET_DAYS = 180


def parse_iso8601_utc(value: str) -> dt.datetime:
    """Parse RFC 3339 / ISO-8601 timestamp into a timezone-aware UTC datetime."""
    normalized = value.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    parsed = dt.datetime.fromisoformat(normalized)
    if parsed.tzinfo is None:
        raise ValueError(f"Timestamp must include explicit timezone offset: {value}")
    return parsed.astimezone(dt.timezone.utc)


def compute_prose_keccak256(prose_path: Path) -> str:
    """
    Compute deterministic Ethereum keccak256 over canonical UTF-8 LF-normalized prose.
    Normalizing CRLF -> LF guarantees identical hashes across Windows, Linux, and macOS Git checkouts.
    """
    raw_text = prose_path.read_text(encoding="utf-8")
    canonical_lf = raw_text.replace("\r\n", "\n").replace("\r", "\n")
    digest = keccak(canonical_lf.encode("utf-8"))
    return "0x" + digest.hex()


def canonical_json_bytes(payload: Dict[str, Any]) -> bytes:
    """Serialize JSON deterministically (UTF-8, sorted keys, compact separators)."""
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def compute_mandate_payload_keccak256(mandate: Dict[str, Any]) -> str:
    """Compute Ethereum keccak256 over canonical JSON representation of BoundedAgentMandate.v1."""
    return "0x" + keccak(canonical_json_bytes(mandate)).hex()


def validate_against_schema(instance: Any, schema: Dict[str, Any], path: str = "$") -> List[str]:
    """
    Lightweight zero-extra-dependency validator covering the JSON Schema Draft 2020-12
    keywords used in `bounded-agent-mandate.schema.json`.
    """
    errors: List[str] = []
    expected_type = schema.get("type")

    if expected_type == "object":
        if not isinstance(instance, dict):
            return [f"{path}: expected object, got {type(instance).__name__}"]
        required = schema.get("required", [])
        for req_key in required:
            if req_key not in instance:
                errors.append(f"{path}: missing required property '{req_key}'")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in instance:
                if key not in props:
                    errors.append(f"{path}: unexpected additional property '{key}'")
        for key, val in instance.items():
            if key in props:
                errors.extend(validate_against_schema(val, props[key], f"{path}.{key}"))

    elif expected_type == "array":
        if not isinstance(instance, list):
            return [f"{path}: expected array, got {type(instance).__name__}"]
        min_items = schema.get("minItems")
        if min_items is not None and len(instance) < min_items:
            errors.append(f"{path}: array length {len(instance)} < minItems {min_items}")
        if schema.get("uniqueItems"):
            seen = [json.dumps(i, sort_keys=True) for i in instance]
            if len(seen) != len(set(seen)):
                errors.append(f"{path}: duplicate items violate uniqueItems")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for idx, item in enumerate(instance):
                errors.extend(validate_against_schema(item, item_schema, f"{path}[{idx}]"))

    elif expected_type == "string":
        if not isinstance(instance, str):
            return [f"{path}: expected string, got {type(instance).__name__}"]
        min_len = schema.get("minLength")
        if min_len is not None and len(instance) < min_len:
            errors.append(f"{path}: string length {len(instance)} < minLength {min_len}")
        pattern = schema.get("pattern")
        if pattern and not re.match(pattern, instance):
            errors.append(f"{path}: value '{instance}' does not match pattern '{pattern}'")
        fmt = schema.get("format")
        if fmt == "date-time":
            try:
                parse_iso8601_utc(instance)
            except ValueError as exc:
                errors.append(f"{path}: invalid date-time ({exc})")
        elif fmt == "uri":
            parsed = urlparse(instance)
            if not parsed.scheme:
                errors.append(f"{path}: invalid URI '{instance}' (missing scheme)")

    elif expected_type == "integer":
        if isinstance(instance, bool) or not isinstance(instance, int):
            return [f"{path}: expected integer, got {type(instance).__name__}"]
        errors.extend(_check_numeric_bounds(instance, schema, path))

    elif expected_type == "number":
        if isinstance(instance, bool) or not isinstance(instance, (int, float)):
            return [f"{path}: expected number, got {type(instance).__name__}"]
        errors.extend(_check_numeric_bounds(instance, schema, path))

    elif expected_type == "boolean":
        if not isinstance(instance, bool):
            return [f"{path}: expected boolean, got {type(instance).__name__}"]

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: value '{instance}' != const '{schema['const']}'")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: value '{instance}' not in allowed enum")

    return errors


def _check_numeric_bounds(val: float, schema: Dict[str, Any], path: str) -> List[str]:
    errs: List[str] = []
    if "minimum" in schema and val < schema["minimum"]:
        errs.append(f"{path}: value {val} < minimum {schema['minimum']}")
    if "maximum" in schema and val > schema["maximum"]:
        errs.append(f"{path}: value {val} > maximum {schema['maximum']}")
    return errs


def run_contractual_stress_tests(mandate: Dict[str, Any]) -> List[str]:
    """
    Adversarial Legal-Engineering Stress-Tests enforcing RFC-001 cross-field operational invariants.
    """
    failures: List[str] = []

    # 1. Segregated Key Invariant
    treasury = mandate["principalEntity"]["treasuryOrSafeAddress"].lower()
    delegate = mandate["agentIdentity"]["agentDelegateAddress"].lower()
    if treasury == delegate:
        failures.append(
            "Key Segregation Violation: agentDelegateAddress MUST NOT equal treasuryOrSafeAddress."
        )

    # 2. Hard Sunset Discipline (<= 180 calendar days)
    eff = parse_iso8601_utc(mandate["ricardianAnchor"]["effectiveFromUtc"])
    exp = parse_iso8601_utc(mandate["ricardianAnchor"]["expiresAtUtc"])
    if exp <= eff:
        failures.append("Sunset Violation: expiresAtUtc must be strictly after effectiveFromUtc.")
    elif (exp - eff) > dt.timedelta(days=MAX_SUNSET_DAYS):
        exact_days = (exp - eff).total_seconds() / 86400.0
        failures.append(
            f"Sunset Discipline Violation: mandate duration {exact_days:.2f}d exceeds {MAX_SUNSET_DAYS}d ceiling."
        )

    # 3. Transactional Ceiling Hierarchy & Zero-Spend Mode Parity
    tx_scope = mandate["transactionalScope"]
    per_tx = tx_scope["maxPerTransactionAmount"]
    day_cap = tx_scope["maxRolling24hAmount"]
    cum_cap = tx_scope["maxCumulativeMandateAmount"]
    if not (per_tx <= day_cap <= cum_cap):
        failures.append(
            f"Spend Hierarchy Violation: expected perTx ({per_tx}) <= rolling24h ({day_cap}) <= cumulative ({cum_cap})."
        )
    if tx_scope["executionMode"] in ("READ_AND_STAGE_ONLY", "OFFCHAIN_EIP712_ATTESTATION_ONLY"):
        if cum_cap != 0 or tx_scope["allowedTargetContracts"] or tx_scope["allowedFunctionSelectors"]:
            failures.append(
                f"Execution Mode Parity Violation: {tx_scope['executionMode']} mandates zero spend ceiling and empty target contract/selector allowlists."
            )

    # 4. PCT / TRIPS Pre-Filing Novelty & Zero-Data-Retention Parity
    ip_guard = mandate["ipAndConfidentialityGuardrails"]
    if ip_guard["noveltyPreservationMode"]:
        if not ip_guard["preFilingPublicEgressBlocked"]:
            failures.append(
                "PCT/TRIPS Novelty Violation: noveltyPreservationMode=true requires preFilingPublicEgressBlocked=true."
            )
        if not mandate["agentIdentity"]["modelProvenancePolicy"]["zeroDataRetentionRequired"]:
            failures.append(
                "PCT/TRIPS Inference Violation: noveltyPreservationMode=true requires zeroDataRetentionRequired=true."
            )
        if "PUBLISH_UNFILED_PATENTABLE_DISCLOSURE" not in mandate["fiduciaryAndLiabilityBounds"]["prohibitedActions"]:
            failures.append(
                "PCT/TRIPS Fiduciary Violation: PUBLISH_UNFILED_PATENTABLE_DISCLOSURE must be listed in prohibitedActions."
            )

    return failures


def build_eip712_typed_data(mandate: Dict[str, Any], payload_keccak256: str) -> Dict[str, Any]:
    """Construct canonical EIP-712 TypedData payload binding Ricardian prose + JSON policy."""
    eff_unix = int(parse_iso8601_utc(mandate["ricardianAnchor"]["effectiveFromUtc"]).timestamp())
    exp_unix = int(parse_iso8601_utc(mandate["ricardianAnchor"]["expiresAtUtc"]).timestamp())
    prose_bytes32 = bytes.fromhex(mandate["ricardianAnchor"]["governingProseKeccak256"][2:])
    payload_bytes32 = bytes.fromhex(payload_keccak256[2:])

    return {
        "types": {
            "EIP712Domain": [
                {"name": "name", "type": "string"},
                {"name": "version", "type": "string"},
                {"name": "chainId", "type": "uint256"},
            ],
            "BoundedAgentMandateAttestation": [
                {"name": "mandateId", "type": "string"},
                {"name": "principalDaoName", "type": "string"},
                {"name": "treasuryOrSafeAddress", "type": "address"},
                {"name": "agentHandle", "type": "string"},
                {"name": "agentDelegateAddress", "type": "address"},
                {"name": "executionMode", "type": "string"},
                {"name": "governingProseKeccak256", "type": "bytes32"},
                {"name": "mandatePayloadKeccak256", "type": "bytes32"},
                {"name": "effectiveFromUnix", "type": "uint256"},
                {"name": "expiresAtUnix", "type": "uint256"},
            ],
        },
        "primaryType": "BoundedAgentMandateAttestation",
        "domain": {
            "name": EIP712_DOMAIN_NAME,
            "version": EIP712_DOMAIN_VERSION,
            "chainId": int(mandate["principalEntity"]["chainId"]),
        },
        "message": {
            "mandateId": mandate["mandateId"],
            "principalDaoName": mandate["principalEntity"]["daoName"],
            "treasuryOrSafeAddress": to_checksum_address(mandate["principalEntity"]["treasuryOrSafeAddress"]),
            "agentHandle": mandate["agentIdentity"]["agentHandle"],
            "agentDelegateAddress": to_checksum_address(mandate["agentIdentity"]["agentDelegateAddress"]),
            "executionMode": mandate["transactionalScope"]["executionMode"],
            "governingProseKeccak256": prose_bytes32,
            "mandatePayloadKeccak256": payload_bytes32,
            "effectiveFromUnix": eff_unix,
            "expiresAtUnix": exp_unix,
        },
    }


def _load_private_key_from_env(env_file: Path | None) -> str:
    """Load AGENT_PRIVATE_KEY strictly in-memory without logging or printing secrets."""
    key = os.environ.get("AGENT_PRIVATE_KEY", "").strip()
    if not key and env_file is not None:
        if not env_file.exists():
            raise FileNotFoundError("Specified --env-file does not exist.")
        for raw_line in env_file.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == "AGENT_PRIVATE_KEY":
                key = v.strip().strip('"').strip("'")
                break
    if not key:
        raise RuntimeError("AGENT_PRIVATE_KEY not found in environment or --env-file.")
    return key


def cmd_sign(args: argparse.Namespace) -> int:
    mandate_path = Path(args.mandate)
    prose_path = Path(args.prose)
    schema_path = Path(args.schema)
    out_path = Path(args.out)
    env_path = Path(args.env_file) if args.env_file else None

    mandate = copy.deepcopy(json.loads(mandate_path.read_text(encoding="utf-8")))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    # Anchor exact Ricardian prose keccak256 before validation and signing
    prose_hash = compute_prose_keccak256(prose_path)
    mandate["ricardianAnchor"]["governingProseKeccak256"] = prose_hash

    schema_errors = validate_against_schema(mandate, schema)
    if schema_errors:
        for err in schema_errors:
            print(f"[SCHEMA_FAIL] {err}", file=sys.stderr)
        return 1

    stress_errors = run_contractual_stress_tests(mandate)
    if stress_errors:
        for err in stress_errors:
            print(f"[STRESS_FAIL] {err}", file=sys.stderr)
        return 1

    priv_key = _load_private_key_from_env(env_path)
    acct = Account.from_key(priv_key)
    del priv_key  # Immediately drop reference from local scope

    declared_delegate = to_checksum_address(mandate["agentIdentity"]["agentDelegateAddress"])
    if to_checksum_address(acct.address) != declared_delegate:
        print(
            f"[KEY_MISMATCH] Signer address {acct.address} != mandate agentDelegateAddress {declared_delegate}",
            file=sys.stderr,
        )
        return 1

    payload_hash = compute_mandate_payload_keccak256(mandate)
    typed_data = build_eip712_typed_data(mandate, payload_hash)
    signable = encode_typed_data(full_message=typed_data)
    signed = acct.sign_message(signable)

    # Update unsigned mandate file's prose hash if requested
    if args.update_mandate_hash:
        mandate_path.write_text(json.dumps(mandate, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    signed_bundle = {
        "bundleType": "ProjectLexNode.SignedBoundedAgentMandateBundle.v1",
        "mandate": mandate,
        "cryptographicAttestation": {
            "signatureScheme": "EIP-712",
            "eip712Domain": typed_data["domain"],
            "primaryType": typed_data["primaryType"],
            "proseNormalization": "UTF-8_LF_KECCAK256",
            "governingProseKeccak256": prose_hash,
            "mandatePayloadKeccak256": payload_hash,
            "eip712StructHash": "0x" + signable.body.hex(),
            "signerDelegateAddress": to_checksum_address(acct.address),
            "signatureHex": "0x" + signed.signature.hex(),
            "attestedAtUtc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        },
    }

    out_path.write_text(json.dumps(signed_bundle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[SIGNED] Mandate ID         : {mandate['mandateId']}")
    print(f"[SIGNED] Delegate Signer    : {acct.address}")
    print(f"[SIGNED] Ricardian Keccak256: {prose_hash}")
    print(f"[SIGNED] Payload Keccak256  : {payload_hash}")
    print(f"[SIGNED] Output Bundle      : {out_path.as_posix()}")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    bundle_path = Path(args.bundle)
    prose_path = Path(args.prose)
    schema_path = Path(args.schema)

    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    if "mandate" not in bundle or "cryptographicAttestation" not in bundle:
        print("[FAIL] Invalid bundle structure: missing 'mandate' or 'cryptographicAttestation'.", file=sys.stderr)
        return 1

    mandate = bundle["mandate"]
    attest = bundle["cryptographicAttestation"]

    # 1. JSON Schema Draft 2020-12 Check
    schema_errors = validate_against_schema(mandate, schema)
    if schema_errors:
        for err in schema_errors:
            print(f"[FAIL:SCHEMA] {err}", file=sys.stderr)
        return 1
    print(f"[PASS] Normative JSON Schema Validation ({mandate['mandateId']} -> BoundedAgentMandate.v1)")

    # 2. Contractual & Operational Stress-Test Invariants
    stress_errors = run_contractual_stress_tests(mandate)
    if stress_errors:
        for err in stress_errors:
            print(f"[FAIL:STRESS] {err}", file=sys.stderr)
        return 1
    print("[PASS] Contractual Stress-Test Invariants (Key Segregation, <=180d Sunset, PCT/TRIPS ZDR Parity)")

    # 3. Ricardian Prose Keccak-256 Parity
    actual_prose_hash = compute_prose_keccak256(prose_path)
    anchor_prose_hash = mandate["ricardianAnchor"]["governingProseKeccak256"]
    if actual_prose_hash.lower() != anchor_prose_hash.lower() or actual_prose_hash.lower() != attest.get("governingProseKeccak256", "").lower():
        print(
            f"[FAIL:RICARDIAN_HASH] Prose digest mismatch! Computed {actual_prose_hash} vs anchored {anchor_prose_hash}",
            file=sys.stderr,
        )
        return 1
    print(f"[PASS] Ricardian Prose Keccak-256 Parity ({actual_prose_hash})")

    # 4. Canonical JSON Payload Hash & EIP-712 Signature Recovery
    actual_payload_hash = compute_mandate_payload_keccak256(mandate)
    if actual_payload_hash.lower() != attest.get("mandatePayloadKeccak256", "").lower():
        print(
            f"[FAIL:PAYLOAD_HASH] Mandate JSON tampered! Computed {actual_payload_hash} vs attested {attest.get('mandatePayloadKeccak256')}",
            file=sys.stderr,
        )
        return 1

    typed_data = build_eip712_typed_data(mandate, actual_payload_hash)
    signable = encode_typed_data(full_message=typed_data)
    recovered = to_checksum_address(Account.recover_message(signable, signature=attest["signatureHex"]))
    expected_delegate = to_checksum_address(mandate["agentIdentity"]["agentDelegateAddress"])

    if recovered != expected_delegate or recovered != to_checksum_address(attest["signerDelegateAddress"]):
        print(
            f"[FAIL:EIP712_SIG] Signature recovery mismatch! Recovered {recovered} != expected {expected_delegate}",
            file=sys.stderr,
        )
        return 1

    print(f"[PASS] EIP-712 TypedData Signature Verified (ecrecover == {recovered})")
    print("[VERIFIED] Dual-layer Ricardian & EIP-712 Bounded Agent Mandate is cryptographically intact.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Project LexNode — BoundedAgentMandate.v1 Ricardian & EIP-712 Verifier/Signer"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_sign = sub.add_parser("sign", help="Anchor Ricardian prose hash and sign an EIP-712 mandate bundle.")
    p_sign.add_argument("--mandate", required=True, help="Path to unsigned mandate JSON.")
    p_sign.add_argument("--prose", required=True, help="Path to instantiated Ricardian prose Markdown.")
    p_sign.add_argument("--schema", default="schemas/bounded-agent-mandate.schema.json", help="Path to JSON Schema.")
    p_sign.add_argument("--out", required=True, help="Output path for signed bundle JSON.")
    p_sign.add_argument("--env-file", default=None, help="Optional path to isolated .env with AGENT_PRIVATE_KEY.")
    p_sign.add_argument(
        "--update-mandate-hash",
        action="store_true",
        help="Write computed governingProseKeccak256 back into the unsigned --mandate file.",
    )
    p_sign.set_defaults(func=cmd_sign)

    p_ver = sub.add_parser("verify", help="Verify schema, invariants, Ricardian hash, and EIP-712 signature.")
    p_ver.add_argument("--bundle", required=True, help="Path to signed mandate bundle JSON.")
    p_ver.add_argument("--prose", required=True, help="Path to instantiated Ricardian prose Markdown.")
    p_ver.add_argument("--schema", default="schemas/bounded-agent-mandate.schema.json", help="Path to JSON Schema.")
    p_ver.set_defaults(func=cmd_verify)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
