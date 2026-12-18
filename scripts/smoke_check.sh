#!/bin/bash
set -e
mkdir -p output
rm -f output/smoke-results.csv
docker run --rm -v "$PWD/output:/app/output" calculator:ci python batch_runner.py /app/data/smoke.csv /app/output/smoke-results.csv
diff --strip-trailing-cr -u data/smoke-expected.csv output/smoke-results.csv
