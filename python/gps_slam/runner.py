"""Python 3.11 launcher for the C++ GPS-SLAM backend."""

from __future__ import annotations

from pathlib import Path

import gps_slam_cpp


def run_slam(config_path: str | Path) -> int:
    """Run GPS-SLAM with a YAML config file via the C++ backend."""
    path = Path(config_path).expanduser().resolve()
    return int(gps_slam_cpp.run_slam(str(path)))
