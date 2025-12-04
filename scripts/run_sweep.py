import argparse, pandas as pd, os
from policy_baselines import sweep

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--patients', required=True)
    ap.add_argument('--donors', required=True)

    # Accept string so "None" can be passed from bash script
    ap.add_argument('--sample_patients', default=None)
    ap.add_argument('--sample_donors', default=None)

    ap.add_argument('--alphas', type=float, nargs='+', default=[0.25,0.5,0.75])
    ap.add_argument('--etas', type=float, nargs='+', default=[0.0, 1.0])
    ap.add_argument('--group_col', type=str, default='Ethnicity')
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--outdir', type=str, default='figures')
    args = ap.parse_args()

    # ---- FIX: convert "None" (string) into Python None ----
    if isinstance(args.sample_patients, str) and args.sample_patients == "None":
        sample_patients = None
    elif args.sample_patients is None:
        sample_patients = None
    else:
        sample_patients = int(args.sample_patients)

    if isinstance(args.sample_donors, str) and args.sample_donors == "None":
        sample_donors = None
    elif args.sample_donors is None:
        sample_donors = None
    else:
        sample_donors = int(args.sample_donors)
    # --------------------------------------------------------

    os.makedirs(args.outdir, exist_ok=True)

    df, allocs = sweep(
        args.patients,
        args.donors,
        args.alphas,
        args.etas,
        sample_patients=sample_patients,
        sample_donors=sample_donors,
        seed=args.seed,
        group_col=args.group_col
    )

    df.to_csv('data/summary.csv', index=False)
    print(df)

if __name__ == '__main__':
    main()
