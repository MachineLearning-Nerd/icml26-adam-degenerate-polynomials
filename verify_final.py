"""Fail-closed verification for the normalized Adam reproduction repository."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXPECTED_REPO = "MachineLearning-Nerd/icml26-adam-degenerate-polynomials"
EXPECTED_IDENTITY = "MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>"
EXPECTED_PAPER_SHA256 = (
    "1a3f05ff0b6faec91a86c17d4dc8919b7ee89e1ee48a44dcaf6b1699b2abce17"
)
EXPECTED_BRANCHES = {
    "main",
    "baseline/claims-1-4",
    "experiment/claims-5-6-phase-diagram",
}
EXPECTED_CLAIM_STATUSES = {
    "claim_1": "VERIFIED_SCOPED",
    "claim_2": "VERIFIED_SCOPED",
    "claim_3": "VERIFIED_SCOPED_DERIVED",
    "claim_4": "VERIFIED_SCOPED",
    "claim_5": "VERIFIED_SCOPED",
    "claim_6": "VERIFIED_SCOPED",
}
DOC_FILES = (
    "README.md",
    "STATUS.md",
    "claims.md",
    "CLAIM_EVIDENCE.md",
    "BRANCH_AUDIT.md",
    "SOURCE_AUDIT.md",
    "SOURCE_MANIFEST.md",
    "ENVIRONMENT.md",
    "CITATION.cff",
    "EVIDENCE_MANIFEST.json",
)


class VerificationError(Exception):
    pass


def run(*args: str, cwd: Path = ROOT) -> str:
    result = subprocess.run(
        list(args),
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        raise VerificationError(f"command failed ({' '.join(args)}): {detail}")
    return result.stdout.strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_main_json(relative: str) -> dict:
    path = ROOT / relative
    try:
        value = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise VerificationError(f"invalid JSON {relative}: {exc}") from exc
    if not isinstance(value, dict):
        raise VerificationError(f"JSON object expected: {relative}")
    return value


def branch_inventory() -> set[str]:
    refs = run(
        "git",
        "for-each-ref",
        "--format=%(refname)",
        "refs/heads",
        "refs/remotes/origin",
    ).splitlines()
    names: set[str] = set()
    for ref in refs:
        if ref.startswith("refs/heads/"):
            names.add(ref.removeprefix("refs/heads/"))
        elif ref.startswith("refs/remotes/origin/"):
            name = ref.removeprefix("refs/remotes/origin/")
            if name not in {"", "HEAD"}:
                names.add(name)
    return names


def show_file(branch: str, relative: str) -> str:
    candidates = (
        f"refs/heads/{branch}",
        f"refs/remotes/origin/{branch}",
        branch,
    )
    for ref in candidates:
        result = subprocess.run(
            ["git", "show", f"{ref}:{relative}"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode == 0:
            return result.stdout
    raise VerificationError(f"missing {relative} on {branch}")


def branch_json(branch: str, relative: str) -> dict:
    try:
        value = json.loads(show_file(branch, relative))
    except json.JSONDecodeError as exc:
        raise VerificationError(f"invalid branch JSON {branch}:{relative}: {exc}") from exc
    if not isinstance(value, dict):
        raise VerificationError(f"branch JSON object expected: {branch}:{relative}")
    return value


def branch_csv(branch: str, relative: str) -> list[dict[str, str]]:
    try:
        return list(csv.DictReader(io.StringIO(show_file(branch, relative))))
    except csv.Error as exc:
        raise VerificationError(f"invalid branch CSV {branch}:{relative}: {exc}") from exc


def check_git_state() -> dict:
    require(not run("git", "status", "--porcelain"), "working tree is not clean")
    require(run("git", "symbolic-ref", "--short", "HEAD") == "main", "HEAD is not main")
    remote = run("git", "config", "--get", "remote.origin.url")
    normalized_remote = remote.rstrip("/").removesuffix(".git")
    require(
        normalized_remote
        in {
            f"https://github.com/{EXPECTED_REPO}",
            f"git@github.com:{EXPECTED_REPO}",
        },
        f"origin is not the final repository: {remote}",
    )
    observed = branch_inventory()
    require(observed == EXPECTED_BRANCHES, f"branch inventory mismatch: {sorted(observed)}")

    identity_lines = run(
        "git",
        "log",
        "--all",
        "--format=%an <%ae>|%cn <%ce>",
    ).splitlines()
    expected_line = f"{EXPECTED_IDENTITY}|{EXPECTED_IDENTITY}"
    require(bool(identity_lines), "no reachable commits found")
    require(
        set(identity_lines) == {expected_line},
        f"non-canonical author or committer found: {sorted(set(identity_lines))}",
    )
    messages = run("git", "log", "--all", "--format=%B")
    require("co-authored-by:" not in messages.lower(), "co-author trailer found")
    return {
        "remote": remote,
        "branches": sorted(observed),
        "reachable_commit_count": len(identity_lines),
    }


def check_docs_and_manifest() -> tuple[dict, dict]:
    for relative in DOC_FILES:
        require((ROOT / relative).is_file(), f"required documentation missing: {relative}")

    manifest = load_main_json("EVIDENCE_MANIFEST.json")
    repository = manifest.get("repository", {})
    require(repository.get("name") == EXPECTED_REPO, "manifest repository name is stale")
    require(repository.get("default_branch") == "main", "manifest default branch is stale")
    require(repository.get("attribution") == EXPECTED_IDENTITY, "manifest attribution is stale")
    require(repository.get("independent_code") is True, "independent-code audit is missing")
    require(repository.get("official_source_audited") is True, "source audit flag is missing")
    require(
        manifest.get("collection_status") == "VERIFIED_SCOPED_WITH_LIVE_SCORE_PENDING",
        "manifest collection status is stale",
    )

    claims = manifest.get("claims", {})
    require(set(claims) == set(EXPECTED_CLAIM_STATUSES), "manifest claim set is incomplete")
    for claim_id, expected_status in EXPECTED_CLAIM_STATUSES.items():
        claim = claims[claim_id]
        require(claim.get("status") == expected_status, f"{claim_id} status is stale")
        branch = claim.get("branch")
        require(branch in EXPECTED_BRANCHES, f"{claim_id} branch is invalid: {branch}")
        for relative in claim.get("evidence", []):
            require(show_file(branch, relative), f"{claim_id} evidence is empty: {relative}")

    gate = manifest.get("release_gate", {})
    require(gate.get("all_current_claims_terminal") is True, "claims are not terminal")
    require(gate.get("paper_source_hashed") is True, "paper source is not hashed")
    require(gate.get("branch_evidence_mapped") is True, "branch evidence map is missing")
    require(gate.get("live_judge_pending") is True, "live-judge boundary is missing")
    require("Thank you" in manifest.get("thank_you", ""), "thank-you note is missing")

    for relative in DOC_FILES:
        if relative in {"BRANCH_AUDIT.md", "EVIDENCE_MANIFEST.json"}:
            continue
        text = (ROOT / relative).read_text(errors="replace")
        require(
            "icml26-repro-uYWVGk1Qt0-adam-degenerate-polynomials" not in text,
            f"old repository name remains in {relative}",
        )
        require("orx/" not in text, f"legacy branch name remains in {relative}")

    report = (ROOT / "reports/phase-diagram/report.md").read_text(errors="replace")
    require("baseline/claims-1-4" in report, "report lacks final baseline branch")
    require("experiment/claims-5-6-phase-diagram" in report, "report lacks final experiment branch")
    require("orx/" not in report, "report contains a legacy branch name")
    require("Thank you" in (ROOT / "README.md").read_text(), "README thank-you note is missing")
    require(
        EXPECTED_REPO in (ROOT / "CITATION.cff").read_text(),
        "CITATION.cff repository URL is stale",
    )
    branch_audit = (ROOT / "BRANCH_AUDIT.md").read_text()
    for branch in EXPECTED_BRANCHES:
        require(branch in branch_audit, f"branch audit omits {branch}")
    require("orx/baseline-claims-1-4-regression" in branch_audit, "legacy baseline mapping is missing")
    require(
        "orx/claims-5-6-three-regimes-phase-diagram" in branch_audit,
        "legacy experiment mapping is missing",
    )
    return manifest, claims


def check_paper() -> str:
    paper = ROOT / "paper.pdf"
    require(paper.is_file(), "paper.pdf is missing")
    digest = sha256(paper)
    require(digest == EXPECTED_PAPER_SHA256, f"paper hash mismatch: {digest}")
    return digest


def check_baseline_evidence() -> dict:
    branch = "baseline/claims-1-4"
    summary = branch_json(branch, "outputs/summary.json")
    require(summary.get("claim_1") == "verified", "baseline Claim 1 is not verified")
    require(summary.get("claim_2") == "verified", "baseline Claim 2 is not verified")

    rates = branch_csv(branch, "outputs/adam_linear_rates.csv")
    require({int(row["degree"]) for row in rates} == {4, 6, 8, 10}, "baseline degree set changed")
    require(
        max(float(row["relative_slope_error"]) for row in rates) < 2e-4,
        "Adam slope acceptance failed",
    )
    require(
        min(float(row["fit_r2"]) for row in rates) > 0.999999,
        "Adam fit quality acceptance failed",
    )
    reference_steps = {
        int(row["degree"]): int(row["steps_to_1e-20"])
        for row in rates
    }
    require(
        [reference_steps[k] for k in (4, 6, 8)] == [3384, 5818, 8274],
        "baseline reference threshold counts changed",
    )

    slow = branch_csv(branch, "outputs/gd_momentum_power_laws.csv")
    require({row["optimizer"] for row in slow} == {"GD", "Momentum"}, "slow controls incomplete")
    require(
        max(
            abs(float(row["fitted_exponent"]) - float(row["analytic_exponent"]))
            for row in slow
        )
        < 3e-4,
        "GD or momentum exponent acceptance failed",
    )
    decoupling = branch_csv(branch, "outputs/decoupling.csv")
    require(
        max(
            abs(float(row["median_v_ratio"]) - float(row["target_beta2"]))
            for row in decoupling
        )
        < 1e-12,
        "second-moment ratio acceptance failed",
    )
    require(
        min(float(row["decoupling_r2"]) for row in decoupling) > 0.999999,
        "decoupling fit quality acceptance failed",
    )
    for relative in (
        "outputs/hitting_times.csv",
        "outputs/rmsprop_control.csv",
        "reproduction/reproduce.py",
        "reproduction/test_reproduction.py",
    ):
        require(show_file(branch, relative), f"baseline evidence missing: {relative}")
    return {
        "claim_1_max_relative_slope_error": max(
            float(row["relative_slope_error"]) for row in rates
        ),
        "claim_2_max_exponent_error": max(
            abs(float(row["fitted_exponent"]) - float(row["analytic_exponent"]))
            for row in slow
        ),
    }


def check_phase_evidence() -> dict:
    branch = "experiment/claims-5-6-phase-diagram"
    summary = branch_json(branch, "outputs/summary.json")
    require(summary.get("claim_5") == "verified", "phase Claim 5 is not verified")
    require(summary.get("claim_6") == "verified", "phase Claim 6 is not verified")

    regimes = {
        row["regime"]: row
        for row in summary.get("claim_5_regimes", [])
    }
    require(set(regimes) == {"I_stable", "II_spike", "III_signgd"}, "regime set changed")
    for name, row in regimes.items():
        require(row["theoretical_regime"] == name, f"regime classifier mismatch: {name}")
    require(float(regimes["I_stable"]["final_loss"]) < 1e-100, "stable regime did not converge")
    require(float(regimes["II_spike"]["min_loss"]) < 1e-30, "spike regime did not converge transiently")
    require(float(regimes["II_spike"]["spike_ratio"]) > 1e6, "spike negative control failed")
    require(
        float(regimes["III_signgd"]["final_loss"]) > float(summary["signgd_threshold"]),
        "SignGD-like regime reached the convergence threshold",
    )

    metrics = summary.get("claim_6_boundary_metrics", {})
    require(set(metrics) == {"4", "6"}, "phase-diagram degree set changed")
    for degree, row in metrics.items():
        require(float(row["i_vs_noni_accuracy"]) > 0.95, f"k={degree} accuracy failed")
        require(float(row["boundary_mean_rel_error"]) < 0.15, f"k={degree} boundary error failed")
        require(
            float(row["control_wrong_exp_mean_rel_error"])
            > 1.5 * float(row["boundary_mean_rel_error"]),
            f"k={degree} wrong-exponent control failed",
        )
    for relative in (
        "outputs/three_regimes_k4.csv",
        "outputs/regime_I_stable_trajectory.csv",
        "outputs/regime_II_spike_trajectory.csv",
        "outputs/regime_III_signgd_trajectory.csv",
        "outputs/phase_diagram_k4.csv",
        "outputs/phase_diagram_k6.csv",
        "reproduction/phase_diagram.py",
        "reproduction/test_reproduction.py",
    ):
        require(show_file(branch, relative), f"phase evidence missing: {relative}")
    return {
        "claim_5_spike_ratio": float(regimes["II_spike"]["spike_ratio"]),
        "claim_6_k4_accuracy": float(metrics["4"]["i_vs_noni_accuracy"]),
        "claim_6_k6_accuracy": float(metrics["6"]["i_vs_noni_accuracy"]),
    }


def main() -> None:
    git_state = check_git_state()
    manifest, claims = check_docs_and_manifest()
    paper_hash = check_paper()
    baseline = check_baseline_evidence()
    phase = check_phase_evidence()
    result = {
        "pass": True,
        "repository": EXPECTED_REPO,
        "branches": git_state["branches"],
        "canonical_identity": EXPECTED_IDENTITY,
        "reachable_commit_count": git_state["reachable_commit_count"],
        "paper_sha256": paper_hash,
        "claim_statuses": {
            claim_id: claims[claim_id]["status"]
            for claim_id in sorted(claims)
        },
        "collection_status": manifest["collection_status"],
        "baseline_metrics": baseline,
        "phase_metrics": phase,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except VerificationError as exc:
        print(json.dumps({"pass": False, "error": str(exc)}, indent=2))
        raise SystemExit(1)
