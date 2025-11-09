import argparse, pandas as pd
p = argparse.ArgumentParser()
p.add_argument('--table', default='kpis_dispatch.csv')
p.add_argument('--target', type=int, default=45)
args = p.parse_args()

df = pd.read_csv(args.table)
violations = df[df['delay_min'] > args.target]
print(f'Alerts triggered: {len(violations)} rows over target {args.target} min')
print(violations[['shift','delay_min']].head())