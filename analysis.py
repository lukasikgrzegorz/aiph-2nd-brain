import csv
import math

def read_csv(path):
    with open(path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)

def to_float(val):
    try:
        return float(val)
    except:
        return 0.0

data = read_csv("3-Projects/fashion-hero/seller_economics.csv")

# Clean and convert numeric fields
for row in data:
    row['gmv_monthly'] = to_float(row['gmv_monthly'])
    row['commission_rate'] = to_float(row['commission_rate'])
    row['net_margin_contribution'] = to_float(row['net_margin_contribution'])
    row['fh_revenue'] = row['commission_rate'] * row['gmv_monthly']

# Prompt 1: Scatter plot data (gmv_monthly vs commission_rate)
scatter_data = [(row['gmv_monthly'], row['commission_rate']) for row in data]

# Prompt 2: Histogram data (commission_rate)
commissions = [row['commission_rate'] for row in data]

# Prompt 3: Top 20 lists
top_20_gmv = sorted(data, key=lambda x: x['gmv_monthly'], reverse=True)[:20]
top_20_margin = sorted(data, key=lambda x: x['net_margin_contribution'], reverse=True)[:20]

# Prompt 4: Correlations
fields = ['months_active', 'gmv_monthly', 'commission_rate', 'num_orders', 'avg_order_value', 'return_rate', 'return_cost_estimate', 'support_tickets_monthly', 'marketing_spend']
def correlation(x_list, y_list):
    n = len(x_list)
    sum_x = sum(x_list)
    sum_y = sum(y_list)
    sum_x_sq = sum(x*x for x in x_list)
    sum_y_sq = sum(y*y for y in y_list)
    sum_xy = sum(x*y for x, y in zip(x_list, y_list))
    
    numerator = n * sum_xy - sum_x * sum_y
    denominator = math.sqrt((n * sum_x_sq - sum_x**2) * (n * sum_y_sq - sum_y**2))
    if denominator == 0: return 0
    return numerator / denominator

target = [row['net_margin_contribution'] for row in data]
corrs = {}
for field in fields:
    values = [to_float(row[field]) for row in data]
    corrs[field] = correlation(values, target)

# SVG Generation Functions
def generate_scatter_svg(data, filename, x_label, y_label):
    max_x = max(d[0] for d in data)
    max_y = max(d[1] for d in data)
    min_x = min(d[0] for d in data)
    min_y = min(d[1] for d in data)
    
    width = 800
    height = 500
    padding = 60
    
    svg = [f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">']
    svg.append('<rect width="100%" height="100%" fill="white" />')
    
    # Axes
    svg.append(f'<line x1="{padding}" y1="{height-padding}" x2="{width-padding}" y2="{height-padding}" stroke="black" />')
    svg.append(f'<line x1="{padding}" y1="{padding}" x2="{padding}" y2="{height-padding}" stroke="black" />')
    
    for x, y in data:
        px = padding + (x - min_x) / (max_x - min_x) * (width - 2*padding)
        py = height - padding - (y - min_y) / (max_y - min_y) * (height - 2*padding)
        svg.append(f'<circle cx="{px}" cy="{py}" r="3" fill="blue" opacity="0.5" />')
    
    svg.append(f'<text x="{width/2}" y="{height-10}" text-anchor="middle">{x_label}</text>')
    svg.append(f'<text x="15" y="{height/2}" text-anchor="middle" transform="rotate(-90 15,{height/2})">{y_label}</text>')
    svg.append('</svg>')
    
    with open(filename, 'w') as f:
        f.write('\n'.join(svg))

def generate_hist_svg(data, filename, label, bins=20):
    min_v = min(data)
    max_v = max(data)
    range_v = max_v - min_v
    bin_size = range_v / bins
    
    counts = [0] * bins
    for v in data:
        bin_idx = min(int((v - min_v) / bin_size), bins - 1)
        counts[bin_idx] += 1
    
    max_count = max(counts)
    width = 800
    height = 500
    padding = 60
    
    svg = [f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">']
    svg.append('<rect width="100%" height="100%" fill="white" />')
    
    bar_width = (width - 2*padding) / bins
    for i, count in enumerate(counts):
        bar_height = (count / max_count) * (height - 2*padding)
        x = padding + i * bar_width
        y = height - padding - bar_height
        svg.append(f'<rect x="{x}" y="{y}" width="{bar_width-2}" height="{bar_height}" fill="green" />')
    
    svg.append(f'<text x="{width/2}" y="{height-10}" text-anchor="middle">{label}</text>')
    svg.append('</svg>')
    
    with open(filename, 'w') as f:
        f.write('\n'.join(svg))

# Output Files
generate_scatter_svg(scatter_data, "3-Projects/fashion-hero/analyses/scatter_gmv_rev.svg", "Monthly GMV", "Revenue per PLN (Comm Rate)")
generate_hist_svg(commissions, "3-Projects/fashion-hero/analyses/hist_commissions.svg", "Commission Rate")

# Print Summary for Prompt 3
print("--- PROMPT 3: TOP 20 ---")
overlap = set(s['seller_id'] for s in top_20_gmv).intersection(set(s['seller_id'] for s in top_20_margin))
print(f"Overlap: {len(overlap)} sellers")
print("| Rank | Top GMV Seller | GMV | Top Margin Seller | Margin |")
print("|---|---|---|---|---|")
for i in range(20):
    s_gmv = top_20_gmv[i]
    s_marg = top_20_margin[i]
    print(f"| {i+1} | {s_gmv['seller_id']} | {s_gmv['gmv_monthly']:.0f} | {s_marg['seller_id']} | {s_marg['net_margin_contribution']:.0f} |")

# Print Summary for Prompt 4
print("\n--- PROMPT 4: RANKING ---")
sorted_corrs = sorted(corrs.items(), key=lambda x: abs(x[1]), reverse=True)
print("| Variable | Correlation with Margin |")
print("|---|---|")
for var, val in sorted_corrs:
    print(f"| {var} | {val:.4f} |")

