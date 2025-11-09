import argparse, pandas as pd

p = argparse.ArgumentParser()
p.add_argument('--input', required=True)
p.add_argument('--table', default='kpis_dispatch.csv')
args = p.parse_args()

df = pd.read_csv(args.input)
# Minimal cleaning
for c in ['orders_processed','dispatch_delay_min','otd_pct']:
    df[c] = pd.to_numeric(df[c], errors='coerce')

# Save a 'table' as CSV for demo
out = df.rename(columns={'dispatch_delay_min':'delay_min'})
out.to_csv(args.table, index=False)
print('Wrote', args.table)