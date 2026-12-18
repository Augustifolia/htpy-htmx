#!/usr/bin/env bash
for version in 3.11 3.12 3.13 3.14 3.15; do
    echo "=== Python $version ==="
    echo "pytest"
    uv run --python $version pytest
    echo "mypy"
    uv run --python $version mypy .
    echo "ty"
    uv run --python $version ty check
done

echo "black"
black --check .
