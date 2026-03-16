#!/usr/bin/env python3
"""CLI wrapper for Python 3.11."""

from __future__ import annotations

import argparse

from gps_slam import run_slam


def main() -> int:
    parser = argparse.ArgumentParser(description="Run GPS-SLAM through Python bindings")
    parser.add_argument("config", help="Path to the YAML config")
    args = parser.parse_args()
    return run_slam(args.config)


if __name__ == "__main__":
    raise SystemExit(main())
