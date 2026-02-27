#!/bin/bash
# Campaign 2: BDP Phase Diagram — PLN vs EUR under Open Economy
# Maps adoption/unemployment/ER/NFA across full BDP range.
# 21 BDP levels × 2 variants × 30 seeds = 1,260 sims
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

BDP_LEVELS="0 250 500 750 1000 1250 1500 1750 2000 2250 2500 2750 3000 3250 3500 3750 4000 4250 4500 4750 5000"

# Variant: OE PLN
for BDP in $BDP_LEVELS; do
  prefix="c2_oepln_bdp${BDP}"
  echo "=== C2 Phase: BDP=${BDP}, OE PLN ==="
  HH_MODE=individual OPEN_ECON=true java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c2_bdp_phase/oe_pln/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c2_bdp_phase/oe_pln/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c2_bdp_phase/oe_pln/"
done

# Variant: OE EUR
for BDP in $BDP_LEVELS; do
  prefix="c2_oeeur_bdp${BDP}"
  echo "=== C2 Phase: BDP=${BDP}, OE EUR ==="
  HH_MODE=individual OPEN_ECON=true java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" eur > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c2_bdp_phase/oe_eur/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c2_bdp_phase/oe_eur/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c2_bdp_phase/oe_eur/"
done

echo "Campaign 2 complete."
