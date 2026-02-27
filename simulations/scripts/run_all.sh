#!/bin/bash
# Paper 08: Run all 4 campaigns (~2,910 sims, ~10-12 hours)
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=========================================="
echo "  Paper 08: Open Economy Extension"
echo "  4 campaigns, ~2,910 total simulations"
echo "=========================================="

bash "${SCRIPT_DIR}/run_c1_validation.sh"
bash "${SCRIPT_DIR}/run_c2_bdp_phase.sh"
bash "${SCRIPT_DIR}/run_c3_import_content.sh"
bash "${SCRIPT_DIR}/run_c4_factorial.sh"

echo ""
echo "All Paper 08 campaigns complete."
