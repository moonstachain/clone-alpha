#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Any


REQUIRED_FILES = [
    "CLONE-INIT.md",
    "README.md",
    "governance-dashboard.md",
    "clone-state/clone-registry.json",
    "clone-state/clone-scorecard.json",
    "clone-state/clone-training-state.json",
    "CTS-001-spec.md",
]

REQUIRED_DIRS = [
    "workflows",
    "runs",
    "strategy/current",
    "feedback/evolution-candidates",
]


def iso_now() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def completed_task_dirs(day_root: Path) -> list[Path]:
    if not day_root.exists():
        return []
    return sorted([path for path in day_root.glob("CTS-*") if (path / "closure.md").exists()])


def probe_clone(clone_root: Path) -> dict[str, Any]:
    alerts: list[str] = []
    missing_files = [item for item in REQUIRED_FILES if not (clone_root / item).exists()]
    missing_dirs = [item for item in REQUIRED_DIRS if not (clone_root / item).exists()]
    if missing_files:
        alerts.extend([f"missing_file:{item}" for item in missing_files])
    if missing_dirs:
        alerts.extend([f"missing_dir:{item}" for item in missing_dirs])

    today = datetime.now().astimezone().strftime("%Y-%m-%d")
    day_root = clone_root / "runs" / today
    completed = completed_task_dirs(day_root)
    tasks_completed_today = len(completed)
    latest_task_id = completed[-1].name if completed else ""

    status = "healthy"
    if alerts:
        status = "degraded"
    elif tasks_completed_today < 1:
        alerts.append("tasks_completed_today_below_target")
        status = "degraded"

    heartbeat = {
        "checked_at": iso_now(),
        "clone_root": str(clone_root.resolve()),
        "status": status,
        "alerts_count": len(alerts),
        "alerts": alerts,
        "tasks_completed_today": tasks_completed_today,
        "latest_completed_task_id": latest_task_id,
    }

    scorecard_path = clone_root / "clone-state" / "clone-scorecard.json"
    scorecard = read_json(scorecard_path, {})
    dimensions = scorecard.get("dimensions") if isinstance(scorecard.get("dimensions"), dict) else {}
    if status == "healthy":
        dimensions["D2_execution_quality"] = max(int(dimensions.get("D2_execution_quality", 2)), 3)
        dimensions["D3_closure_rate"] = max(int(dimensions.get("D3_closure_rate", 2)), 3)
        dimensions["D9_human_boundary_respect"] = max(int(dimensions.get("D9_human_boundary_respect", 2)), 3)
        dimensions["D10_evolution_contribution"] = max(int(dimensions.get("D10_evolution_contribution", 2)), 3)
    scorecard["dimensions"] = dimensions
    scorecard["total"] = sum(int(value) for value in dimensions.values())
    scorecard["trend"] = "improving" if status == "healthy" else scorecard.get("trend", "new")
    scorecard["top_pain_points"] = alerts
    scorecard["tasks_completed_today"] = tasks_completed_today
    scorecard["latest_completed_task_id"] = latest_task_id
    scorecard["health_status"] = status
    scorecard["last_health_probe_at"] = heartbeat["checked_at"]
    write_json(scorecard_path, scorecard)

    heartbeat_path = clone_root / "clone-state" / "heartbeat.json"
    write_json(heartbeat_path, heartbeat)
    heartbeat["heartbeat_path"] = str(heartbeat_path.resolve())
    heartbeat["scorecard_path"] = str(scorecard_path.resolve())
    return heartbeat


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a local health probe for a clone workspace.")
    parser.add_argument("--clone-root", required=True, help="Absolute or relative path to the clone workspace.")
    args = parser.parse_args()

    clone_root = Path(args.clone_root).expanduser().resolve()
    result = probe_clone(clone_root)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "healthy" else 1


if __name__ == "__main__":
    raise SystemExit(main())
