#!/usr/bin/env python3
"""Diagnose ER blow-up in OPEN_ECON=true test run."""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../simulations/results/test_oe_timeseries.csv', sep=';', decimal=',')

fig, axes = plt.subplots(4, 2, figsize=(14, 16))
fig.suptitle('ER Blow-Up Diagnosis — OPEN_ECON=true, BDP=2000, N=3 seeds', fontsize=14)

# 1. Exchange rate
ax = axes[0, 0]
ax.plot(df['Month'], df['ExRate_mean'])
ax.fill_between(df['Month'], df['ExRate_p05'], df['ExRate_p95'], alpha=0.2)
ax.set_ylabel('PLN/EUR')
ax.set_title('Exchange Rate')
ax.axhline(4.33, ls='--', color='gray', label='Base (4.33)')
ax.axhline(10.0, ls='--', color='red', label='Ceiling (10.0)')
ax.legend(fontsize=8)

# 2. Current Account
ax = axes[0, 1]
ax.plot(df['Month'], df['CurrentAccount_mean'])
ax.fill_between(df['Month'], df['CurrentAccount_p05'], df['CurrentAccount_p95'], alpha=0.2)
ax.set_ylabel('PLN')
ax.set_title('Current Account')
ax.axhline(0, ls='--', color='gray')

# 3. Trade Balance
ax = axes[1, 0]
ax.plot(df['Month'], df['TradeBalance_OE_mean'], label='Trade Balance')
ax.plot(df['Month'], df['Exports_OE_mean'], label='Exports', ls='--')
ax.plot(df['Month'], df['TotalImports_OE_mean'], label='Total Imports', ls='--')
ax.set_ylabel('PLN')
ax.set_title('Trade Balance, Exports, Imports')
ax.legend(fontsize=8)

# 4. NFA
ax = axes[1, 1]
ax.plot(df['Month'], df['NFA_mean'])
ax.set_ylabel('PLN')
ax.set_title('Net Foreign Assets')
ax.axhline(0, ls='--', color='gray')

# 5. Capital Account + FDI
ax = axes[2, 0]
ax.plot(df['Month'], df['CapitalAccount_mean'], label='Capital Account')
ax.plot(df['Month'], df['FDI_mean'], label='FDI', ls='--')
ax.set_ylabel('PLN')
ax.set_title('Capital Account & FDI')
ax.legend(fontsize=8)
ax.axhline(0, ls='--', color='gray')

# 6. Imported Intermediates
ax = axes[2, 1]
ax.plot(df['Month'], df['ImportedInterm_mean'])
ax.set_ylabel('PLN')
ax.set_title('Imported Intermediates')

# 7. Price Level + Inflation
ax = axes[3, 0]
ax.plot(df['Month'], df['PriceLevel_mean'], label='Price Level')
ax2 = ax.twinx()
ax2.plot(df['Month'], df['Inflation_mean'], color='red', label='Inflation')
ax.set_ylabel('Price Level')
ax2.set_ylabel('Inflation', color='red')
ax.set_title('Price Level & Inflation')
ax.set_xlabel('Month')

# 8. Ref Rate + Adoption
ax = axes[3, 1]
ax.plot(df['Month'], df['RefRate_mean'], label='Ref Rate')
ax2 = ax.twinx()
ax2.plot(df['Month'], df['TotalAdoption_mean'], color='green', label='Adoption')
ax.set_ylabel('Ref Rate')
ax2.set_ylabel('Adoption', color='green')
ax.set_title('Ref Rate & Adoption')
ax.set_xlabel('Month')

plt.tight_layout()
plt.savefig('../figures/diagnose_er.png', dpi=150)
plt.close()

# Print key moments
print("=== Key moments ===")
for m in [1, 10, 20, 30, 31, 35, 40, 50, 60, 80, 100, 120]:
    row = df[df['Month'] == m]
    if len(row) == 0:
        continue
    r = row.iloc[0]
    print(f"M{m:3d}: ER={r['ExRate_mean']:8.2f}  CA={r['CurrentAccount_mean']:15.0f}  "
          f"TB={r['TradeBalance_OE_mean']:15.0f}  Exp={r['Exports_OE_mean']:12.0f}  "
          f"Imp={r['TotalImports_OE_mean']:15.0f}  IntImp={r['ImportedInterm_mean']:15.0f}  "
          f"NFA={r['NFA_mean']:18.0f}  PL={r['PriceLevel_mean']:8.2f}  "
          f"Infl={r['Inflation_mean']:8.4f}")
