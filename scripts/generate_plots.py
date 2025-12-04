#!/usr/bin/env python
"""
Generate plots for the kidney allocation paper.
"""
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import os
import matplotlib.patches as mpatches

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--summary', type=str, default='data/summary.csv')
    ap.add_argument('--outdir', type=str, default='figures')
    args = ap.parse_args()
    
    os.makedirs(args.outdir, exist_ok=True)
    df = pd.read_csv(args.summary)

    # -------------------------------
    # Legend handles (reuse everywhere)
    # -------------------------------
    blue_circle = mpatches.Patch(color='blue', label='η = 0 (no fairness)')
    red_square = mpatches.Patch(color='red', label='η = 1 (fairness-aware)')

    # =====================================================================
    # PLOT 1 — Urgency vs Total Benefit
    # =====================================================================
    plt.figure(figsize=(10, 6))

    for _, row in df.iterrows():
        marker = 'o' if row['fairness_eta'] == 0 else 's'
        color = 'blue' if row['fairness_eta'] == 0 else 'red'

        plt.scatter(row['mean_urgency_norm'], row['total_benefit_years'],
                    marker=marker, s=120, alpha=0.7, color=color)

        plt.text(row['mean_urgency_norm'], row['total_benefit_years'],
                 f"{row['policy']}\nα={row['alpha']:.2f}",
                 fontsize=8, ha='left')

    plt.xlabel('Mean Recipient Urgency (normalized)', fontsize=12)
    plt.ylabel('Total Survival Benefit (years)', fontsize=12)
    plt.title('Trade-off: Urgency vs Total Benefit', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)

    # ---- NEW LEGEND POSITION + TEXT ----
    plt.legend(handles=[blue_circle, red_square], loc='lower right', fontsize=10)

    plt.tight_layout()
    outpath = os.path.join(args.outdir, 'tradeoff_urgency_vs_benefit.png')
    plt.savefig(outpath, dpi=300, bbox_inches='tight')
    print(f"Saved {outpath}")
    plt.close()

    # =====================================================================
    # PLOT 2 — Fairness vs Total Benefit
    # =====================================================================
    plt.figure(figsize=(10, 6))

    for _, row in df.iterrows():
        marker = 'o' if row['fairness_eta'] == 0 else 's'
        color = 'blue' if row['fairness_eta'] == 0 else 'red'

        plt.scatter(row['fairness_L1'], row['total_benefit_years'],
                    marker=marker, s=120, alpha=0.7, color=color)

        plt.text(row['fairness_L1'], row['total_benefit_years'],
                 f"{row['policy']}\nα={row['alpha']:.2f}",
                 fontsize=8, ha='left')

    plt.xlabel('Allocation Disparity L1 (lower is fairer)', fontsize=12)
    plt.ylabel('Total Survival Benefit (years)', fontsize=12)
    plt.title('Trade-off: Fairness vs Total Benefit', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)

    # ---- NEW LEGEND ----
    plt.legend(handles=[blue_circle, red_square], loc='upper left', fontsize=10)

    plt.tight_layout()
    outpath = os.path.join(args.outdir, 'tradeoff_fairness_vs_benefit.png')
    plt.savefig(outpath, dpi=300, bbox_inches='tight')
    print(f"Saved {outpath}")
    plt.close()

    # =====================================================================
    # PLOT 3 — Summary bar chart
    # =====================================================================
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    x = range(len(df))

    colors = ['blue' if eta == 0 else 'red' for eta in df['fairness_eta']]

    # -------------------------------
    # LEFT SUBPLOT — benefit bars
    # -------------------------------
    ax1.bar(x, df['total_benefit_years'], color=colors, alpha=0.8)

    for i, (benefit, alpha) in enumerate(zip(df['total_benefit_years'], df['alpha'])):
        ax1.text(i, benefit + benefit*0.01, f"α={alpha:.2f}", ha='center', fontsize=8)

    ax1.set_xlabel('Configuration Index', fontsize=11)
    ax1.set_ylabel('Total Benefit (years)', fontsize=11)
    ax1.set_title('Total Survival Benefit by Configuration', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3, axis='y')

    # -------------------------------
    # RIGHT SUBPLOT — fairness bars
    # -------------------------------
    ax2.bar(x, df['fairness_L1'], color=colors, alpha=0.8)

    for i, (l1, alpha) in enumerate(zip(df['fairness_L1'], df['alpha'])):
        ax2.text(i, l1 + 0.0002, f"α={alpha:.2f}", ha='center', fontsize=8)

    ax2.set_xlabel('Configuration Index', fontsize=11)
    ax2.set_ylabel('Fairness L1 Disparity', fontsize=11)
    ax2.set_title('Allocation Disparity by Configuration', fontsize=12, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y')

    # ---- NEW LEGEND ----
    fig.legend(handles=[blue_circle, red_square],
               loc='lower center', ncol=2, fontsize=10, bbox_to_anchor=(0.5, -0.05))

    plt.tight_layout()
    outpath = os.path.join(args.outdir, 'summary_bars.png')
    plt.savefig(outpath, dpi=300, bbox_inches='tight')
    print(f"Saved {outpath}")
    plt.close()

    print("\nSummary statistics:")
    print(df.to_string())

if __name__ == '__main__':
    main()
