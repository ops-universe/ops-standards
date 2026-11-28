"""Validate canonical identity, dependency and evidence invariants; no network."""
import json
from pathlib import Path
from collections import Counter
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = json.loads("{\"Core AI Engineering\":[\"evalOps\",\"guardOps\",\"ragOps\",\"traceOps\",\"mcpOps\",\"workflowOps\",\"dataOps\"],\"Agent Runtime and Execution\":[\"agentOps\",\"harnessOps\",\"sandboxOps\",\"a2aOps\",\"browserOps\",\"skillOps\",\"humanOps\"],\"Context and Knowledge\":[\"contextOps\",\"memoryOps\",\"promptOps\",\"knowledgeOps\",\"vectorOps\",\"documentOps\"],\"Models and Compute\":[\"modelOps\",\"inferenceOps\",\"fineTuneOps\",\"localOps\",\"edgeOps\",\"gpuOps\",\"cacheOps\"],\"Security and Trust\":[\"securityOps\",\"policyOps\",\"identityOps\",\"privacyOps\",\"auditOps\",\"riskOps\",\"redTeamOps\",\"supplyChainOps\"],\"Quality and Improvement\":[\"testOps\",\"benchmarkOps\",\"feedbackOps\",\"learningOps\",\"simulationOps\",\"syntheticOps\"],\"Delivery and Economics\":[\"gatewayOps\",\"deployOps\",\"costOps\",\"paymentOps\",\"registryOps\",\"marketplaceOps\",\"connectorOps\",\"codeOps\"],\"Multimodal Experience\":[\"voiceOps\",\"multimodalOps\"]}")

def validate(catalog):
    schema = json.loads((ROOT / "schemas/ops-catalog.v1.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(catalog)
    products = catalog["products"]
    names = {p["name"]: p["category"] for p in products}
    expected = {name: group for group, members in EXPECTED.items() for name in members}
    if names != expected or len(names) != len(products):
        raise ValueError("canonical name/category mismatch")
    counts = Counter(p["category"] for p in products)
    if len({c["name"] for c in catalog["categories"]}) != 8 or {c["name"]: c["count"] for c in catalog["categories"]} != counts:
        raise ValueError("category count mismatch")
    for field in ("id", "tagline", "repositoryUrl", "websiteUrl"):
        if len({p[field].casefold() for p in products}) != 51:
            raise ValueError("duplicate " + field)
    by_id = {p["id"]: p for p in products}
    for p in products:
        if p["id"] != p["name"].lower():
            raise ValueError("unstable product identifier")
        for d in p["dependencies"]["mandatory"] + p["dependencies"]["optional"]:
            if d not in by_id or d == p["id"]:
                raise ValueError("unknown or self dependency")
        ev = p["verificationEvidence"]
        if p["maturity"] == "Planned":
            if ev["repository"] != "pending" or ev["releaseAuthorized"]:
                raise ValueError("planned product has incompatible evidence")
        else:
            if ev["repository"] != "verified" or not ev.get("commitSha"):
                raise ValueError("maturity requires repository/commit evidence")
        if p["maturity"] in ("Verified scoped complete", "Developer Preview", "Production ready"):
            if not all(ev.get(k) for k in ("coreRun", "websiteRun", "scopeEvidence")):
                raise ValueError("missing scoped acceptance evidence")
        if p["maturity"] in ("Developer Preview", "Production ready"):
            if not ev["releaseAuthorized"] or ev["website"] != "verified":
                raise ValueError("release authorization and verified website required")
    active, done = set(), set()
    def visit(node):
        if node in active:
            raise ValueError("mandatory dependency cycle")
        if node in done:
            return
        active.add(node)
        for dep in by_id[node]["dependencies"]["mandatory"]:
            visit(dep)
        active.remove(node)
        done.add(node)
    for node in by_id:
        visit(node)

def render(catalog):
    lines = ["# Ops Universe product catalog", "", "Generated from ops-catalog.json; do not edit manually.", "", "Planned URLs are reserved identifiers, not active links. Candidate projects and contracts are unassessed proposals.", ""]
    for group in catalog["categories"]:
        lines.extend(["## " + group["name"], "", "| Product | Scope | Maturity |", "| --- | --- | --- |"])
        for p in catalog["products"]:
            if p["category"] == group["name"]:
                label = p["name"] if p["verificationEvidence"]["repository"] != "verified" else "[" + p["name"] + "](" + p["repositoryUrl"] + ")"
                lines.append("| " + label + " | " + p["description"] + " | " + p["maturity"] + " |")
        lines.append("")
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-docs", action="store_true")
    args = parser.parse_args()
    catalog = json.loads((ROOT / "ops-catalog.json").read_text())
    validate(catalog)
    path = ROOT / "PRODUCT-CATALOG.md"
    if args.write_docs:
        path.write_text(render(catalog), encoding="utf-8")
    elif path.read_text(encoding="utf-8") != render(catalog):
        raise SystemExit("Generated catalog stale")
    print("Validated 51 products in eight domains")
