#!/bin/bash
# Campaign 4: OE × IO Factorial Interaction
# Decomposes interaction between open economy and I-O coupling.
# 5 BDP levels × 6 cells (2 OE × 3 IO) × 30 seeds = 900 sims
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
  # Cell: closed, no I-O (pure baseline)
  prefix="c4_closed_noio_bdp${BDP}"
  echo "=== C4 Factorial: BDP=${BDP}, closed, no I-O ==="
  HH_MODE=individual java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c4_factorial/closed_noio/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c4_factorial/closed_noio/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c4_factorial/closed_noio/"

  # Cell: closed, IO_SCALE=0.50
  prefix="c4_closed_io050_bdp${BDP}"
  echo "=== C4 Factorial: BDP=${BDP}, closed, IO_SCALE=0.50 ==="
  HH_MODE=individual IO_MODE=enabled IO_SCALE=0.50 java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c4_factorial/closed_io050/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c4_factorial/closed_io050/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c4_factorial/closed_io050/"

  # Cell: closed, IO_SCALE=0.75
  prefix="c4_closed_io075_bdp${BDP}"
  echo "=== C4 Factorial: BDP=${BDP}, closed, IO_SCALE=0.75 ==="
  HH_MODE=individual IO_MODE=enabled IO_SCALE=0.75 java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c4_factorial/closed_io075/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c4_factorial/closed_io075/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c4_factorial/closed_io075/"

  # Cell: OE, no I-O
  prefix="c4_oe_noio_bdp${BDP}"
  echo "=== C4 Factorial: BDP=${BDP}, OE, no I-O ==="
  HH_MODE=individual OPEN_ECON=true java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c4_factorial/oe_noio/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c4_factorial/oe_noio/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c4_factorial/oe_noio/"

  # Cell: OE, IO_SCALE=0.50
  prefix="c4_oe_io050_bdp${BDP}"
  echo "=== C4 Factorial: BDP=${BDP}, OE, IO_SCALE=0.50 ==="
  HH_MODE=individual OPEN_ECON=true IO_MODE=enabled IO_SCALE=0.50 java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c4_factorial/oe_io050/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c4_factorial/oe_io050/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c4_factorial/oe_io050/"

  # Cell: OE, IO_SCALE=0.75
  prefix="c4_oe_io075_bdp${BDP}"
  echo "=== C4 Factorial: BDP=${BDP}, OE, IO_SCALE=0.75 ==="
  HH_MODE=individual OPEN_ECON=true IO_MODE=enabled IO_SCALE=0.75 java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
  mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c4_factorial/oe_io075/"
  mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c4_factorial/oe_io075/"
  mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c4_factorial/oe_io075/"
done

echo "Campaign 4 complete."
