#!/usr/bin/env python3
"""Diagnose ER after priceLevel² fix."""

import pandas as pd

df = pd.read_csv('../simulations/results/test_oe_fix_timeseries.csv', sep=';', decimal=',')

print("=== Post-fix ER diagnosis ===")
print(f"{'M':>4} {'ER':>7} {'CA':>15} {'TB':>15} {'Exp':>12} {'TotImp':>15} "
      f"{'IntImp':>15} {'NFA':>18} {'PL':>8} {'Infl':>8} {'KA':>15}")
for m in [1, 5, 10, 15, 20, 25, 30, 31, 35, 40, 50, 60, 80, 100, 120]:
    row = df[df['Month'] == m]
    if len(row) == 0:
        continue
    r = row.iloc[0]
    print(f"M{m:3d}: {r['ExRate_mean']:7.2f}  {r['CurrentAccount_mean']:15.0f}  "
          f"{r['TradeBalance_OE_mean']:15.0f}  {r['Exports_OE_mean']:12.0f}  "
          f"{r['TotalImports_OE_mean']:15.0f}  {r['ImportedInterm_mean']:15.0f}  "
          f"{r['NFA_mean']:18.0f}  {r['PriceLevel_mean']:8.2f}  "
          f"{r['Inflation_mean']:8.4f}  {r['CapitalAccount_mean']:15.0f}")

# Check ratios
print("\n=== Import breakdown at key months ===")
for m in [1, 30, 60, 120]:
    row = df[df['Month'] == m]
    if len(row) == 0:
        continue
    r = row.iloc[0]
    tot = r['TotalImports_OE_mean']
    interm = r['ImportedInterm_mean']
    cons_tech = tot - interm
    print(f"M{m:3d}: Total={tot:12.0f}  Interm={interm:12.0f} ({100*interm/tot if tot else 0:.1f}%)  "
          f"Cons+Tech={cons_tech:12.0f} ({100*cons_tech/tot if tot else 0:.1f}%)")
