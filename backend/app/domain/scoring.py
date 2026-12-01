from decimal import ROUND_HALF_UP, Decimal


def round_half_up(value: float) -> int:
    return int(Decimal(str(value)).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def confidence_score(p: float, i: float, f: float, x: float, k: float) -> int:
    factors = (p, i, f, x, k)
    if any(not 0 <= v <= 1 for v in factors):
        raise ValueError("Confidence factors must be between 0 and 1")
    return max(
        0, min(100, round_half_up(100 * (0.25 * p + 0.25 * i + 0.20 * f + 0.20 * x + 0.10 * k)))
    )


def evidence_confidence(evidence: list) -> int:
    unique = {}
    required = {
        "TRANSACTION": {"amount", "timestamp", "description"},
        "COMMUNICATION": {"content", "timestamp", "authorization_ref"},
        "REGULATORY": {"url", "content_hash"},
    }
    for item in evidence:
        provenance = item.provenance or {}
        source_key = (
            provenance.get("document_path") or provenance.get("source_system") or item.source
        )
        unique.setdefault(source_key, (item, provenance))
    if not unique:
        return 0
    scores = []
    for item, provenance in unique.values():
        data = provenance.get("data", {})
        required_fields = required.get(item.kind, {"summary", "source"})
        present = set(data) | {
            k
            for k in (
                "timestamp",
                "authorization_ref",
                "url",
                "content_hash",
                "source_authenticated",
                "integrity_verified",
            )
            if provenance.get(k) not in (None, "", False)
        }
        completeness = (
            len(required_fields & present) / len(required_fields) if required_fields else 1.0
        )
        p = (
            1.0
            if provenance.get("source_authenticated") is True
            else 0.75
            if provenance.get("source_file")
            else 0.5
        )
        i = (
            1.0
            if provenance.get("integrity_verified") is True
            else 0.75
            if provenance.get("content_hash")
            else 0.5
        )
        f = float(
            provenance.get(
                "freshness_score",
                0.75 if provenance.get("timestamp") or data.get("timestamp") else 0.5,
            )
        )
        x = 1.0 if provenance.get("independent_source_count", 1) >= 2 else 0.5
        scores.append(confidence_score(p, i, f, x, completeness))
    return round_half_up(sum(scores) / len(scores))


def risk_score(s: int, a: int, e: int, d: int, g: int) -> int:
    factors = (s, a, e, d, g)
    if any(not 0 <= v <= 100 for v in factors):
        raise ValueError("Risk factors must be between 0 and 100")
    return round_half_up(0.30 * s + 0.25 * a + 0.20 * e + 0.15 * d + 0.10 * g)


def priority_for(risk: int) -> str:
    if risk >= 85:
        return "P1_CRITICAL"
    if risk >= 70:
        return "P2_HIGH"
    if risk >= 50:
        return "P3_MEDIUM"
    if risk >= 25:
        return "P4_LOW"
    return "P5_INFORMATIONAL"
