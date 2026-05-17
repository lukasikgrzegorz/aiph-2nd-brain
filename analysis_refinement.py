import csv

def read_csv(path):
    with open(path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)

data = read_csv("3-Projects/fashion-hero/seller_economics.csv")

# Prompt 1: GMV Buckets vs Avg Commission
buckets = [0, 10000, 20000, 30000, 40000, 50000, 100000]
bucket_sums = [0] * (len(buckets)-1)
bucket_counts = [0] * (len(buckets)-1)

for row in data:
    gmv = float(row['gmv_monthly'])
    comm = float(row['commission_rate'])
    for i in range(len(buckets)-1):
        if buckets[i] <= gmv < buckets[i+1]:
            bucket_sums[i] += comm
            bucket_counts[i] += 1
            break

print("--- PROMPT 1: GMV BUCKETS VS AVG COMMISSION ---")
for i in range(len(buckets)-1):
    avg = bucket_sums[i] / bucket_counts[i] if bucket_counts[i] > 0 else 0
    print(f"GMV {buckets[i]}-{buckets[i+1]}: Avg Comm {avg:.3f} (N={bucket_counts[i]})")

# Prompt 2: Commission Rate Values
commissions = [float(row['commission_rate']) for row in data]
unique_comms = sorted(list(set(commissions)))
print("\n--- PROMPT 2: UNIQUE COMMISSIONS ---")
# Count occurrences of each unique commission rate
comm_counts = {}
for c in commissions:
    comm_counts[c] = comm_counts.get(c, 0) + 1

for c in sorted(comm_counts.keys()):
    if comm_counts[c] > 10: # Only show common ones
        print(f"Comm: {c:.3f}, Count: {comm_counts[c]}")

# Prompt 4 & 5: Investigation of Margin Drivers
# Let's look at net_margin_contribution / GMV (Margin %)
for row in data:
    gmv = float(row['gmv_monthly'])
    margin = float(row['net_margin_contribution'])
    row['margin_pct'] = margin / gmv if gmv > 0 else 0

avg_margin_pct = sum(row['margin_pct'] for row in data) / len(data)
print(f"\nAvg Margin %: {avg_margin_pct:.4f}")

# Correlate everything with Margin %
fields = ['months_active', 'gmv_monthly', 'commission_rate', 'num_orders', 'avg_order_value', 'return_rate', 'return_cost_estimate', 'support_tickets_monthly', 'marketing_spend']
import math
def correlation(x_list, y_list):
    n = len(x_list)
    sum_x = sum(x_list)
    sum_y = sum(y_list)
    sum_x_sq = sum(x*x for x in x_list)
    sum_y_sq = sum(y*y for y in y_list)
    sum_xy = sum(x*y for x, y in zip(x_list, y_list))
    num = n * sum_xy - sum_x * sum_y
    den = math.sqrt((n * sum_x_sq - sum_x**2) * (n * sum_y_sq - sum_y**2))
    return num / den if den != 0 else 0

target_pct = [row['margin_pct'] for row in data]
print("\nCorrelations with Margin %:")
for field in fields:
    values = [float(row[field]) for row in data]
    c = correlation(values, target_pct)
    print(f"{field}: {c:.4f}")

