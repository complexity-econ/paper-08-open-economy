#!/bin/bash
# Campaign 3: Import Content Sensitivity
# Tests how sectoral import structure affects ER dynamics and adoption.
# 2 BDP levels × 5 profiles × 30 seeds = 300 sims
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

# Import profiles: BPO, Mfg, Ret, Hlt, Pub, Agr
declare -A PROFILES
PROFILES[baseline]="0.15,0.50,0.20,0.15,0.05,0.12"
PROFILES[low]="0.08,0.25,0.10,0.08,0.03,0.06"
PROFILES[high]="0.22,0.75,0.30,0.22,0.08,0.18"
PROFILES[mfg_heavy]="0.05,0.70,0.10,0.05,0.03,0.05"
PROFILES[svc_heavy]="0.25,0.20,0.35,0.20,0.05,0.05"

for PROFILE in baseline low high mfg_heavy svc_heavy; do
  IMPORT_CONTENT="${PROFILES[$PROFILE]}"
  for BDP in 500 2000; do
    prefix="c3_${PROFILE}_bdp${BDP}"
    echo "=== C3 Import: BDP=${BDP}, profile=${PROFILE} ==="
    HH_MODE=individual OPEN_ECON=true OE_IMPORT_CONTENT="${IMPORT_CONTENT}" \
      java -jar "$JAR" "$BDP" "$SEEDS" "$prefix" pln > /dev/null 2>&1
    mv "mc/${prefix}_terminal.csv" "${RESULTS_DIR}/c3_import_content/"
    mv "mc/${prefix}_timeseries.csv" "${RESULTS_DIR}/c3_import_content/"
    mv "mc/${prefix}_hh_terminal.csv" "${RESULTS_DIR}/c3_import_content/"
  done
done

echo "Campaign 3 complete."
