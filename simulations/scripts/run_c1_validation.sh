#!/bin/bash
# Campaign 1: Validation — Closed vs Open Economy
# Confirms OE mechanism activates; SFC/NFA identities hold; ER stable; no regressions.
# 5 BDP levels × 3 modes × 30 seeds = 450 sims
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CORE_DIR="$(cd "${SCRIPT_DIR}/../../../core" && pwd)"
RESULTS_DIR="$(cd "${SCRIPT_DIR}/../results" && pwd)"
JAR="${CORE_DIR}/target/scala-3.5.2/sfc-abm.jar"
SEEDS=30

if [[ ! -f "${JAR}" ]]; then
  echo "ERROR: JAR not found at ${JAR}. Run: cd ${CORE_DIR} && sbt assembly"
  exit 1
fi

cd "${CORE_DIR}"

for BDP in 0 500 1000 2000 3000; do
  # Mode: closed PLN (no OE, pln regime)
  prefix="c1_closed_pln_bdp${BDP}"
  echo "=== C1 Validation: BDP=${BDP}, closed PLN ==="
  HH_MODE=individual java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c1_validation/closed_pln/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c1_validation/closed_pln/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c1_validation/closed_pln/"

  # Mode: open economy PLN
  prefix="c1_oe_pln_bdp${BDP}"
  echo "=== C1 Validation: BDP=${BDP}, OE PLN ==="
  HH_MODE=individual OPEN_ECON=true java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c1_validation/oe_pln/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c1_validation/oe_pln/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c1_validation/oe_pln/"

  # Mode: open economy EUR
  prefix="c1_oe_eur_bdp${BDP}"
  echo "=== C1 Validation: BDP=${BDP}, OE EUR ==="
  HH_MODE=individual OPEN_ECON=true java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" eur > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c1_validation/oe_eur/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c1_validation/oe_eur/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c1_validation/oe_eur/"
done

echo "Campaign 1 complete."
