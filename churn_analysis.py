"""
============================================================
FUTURE INTERNS — Data Science & Analytics Internship
Task 2: Customer Retention & Churn Analysis
Intern  : Shiv Kumar  |  CIN: FIT/MAY26/DS17882
============================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import matplotlib.ticker as mticker
import warnings
warnings.filterwarnings('ignore')

# ── 1. GENERATE DATASET ──────────────────────────────────────────────────────
# Replace this block with: df = pd.read_csv('your_data.csv') for real data

np.random.seed(99)
from datetime import datetime, timedelta

n = 1500
plans   = ['Basic', 'Standard', 'Premium']
regions = ['North', 'South', 'East', 'West', 'Central']
churn_reasons = ['Price too high', 'Found better alternative', 'Not using enough',
                 'Poor customer support', 'Missing features', 'Technical issues']

signup_start = datetime(2023, 1, 1)
rows = []

for i in range(n):
    plan   = np.random.choice(plans, p=[0.40, 0.35, 0.25])
    region = np.random.choice(regions, p=[0.25, 0.20, 0.20, 0.20, 0.15])
    signup_date   = signup_start + timedelta(days=np.random.randint(0, 365))
    churn_prob    = {'Basic': 0.45, 'Standard': 0.28, 'Premium': 0.15}[plan]
    churned       = np.random.random() < churn_prob
    monthly_price = {'Basic': 9.99, 'Standard': 19.99, 'Premium': 39.99}[plan]

    if churned:
        tenure       = np.random.randint(1, 13)
        churn_date   = signup_date + timedelta(days=tenure * 30)
        churn_reason = np.random.choice(churn_reasons)
        status       = 'Churned'
    else:
        tenure       = np.random.randint(3, 25)
        churn_date   = None
        churn_reason = None
        status       = 'Active'

    support_tickets = np.random.poisson(2 if churned else 0.8)
    login_freq      = np.random.randint(1, 8) if churned else np.random.randint(5, 30)
    clv             = round(monthly_price * tenure, 2)
    cohort          = signup_date.strftime('%Y-%m')

    rows.append({
        'CustomerID': f'CUST{1000+i}', 'Plan': plan, 'Region': region,
        'Signup_Date': signup_date.date(),
        'Churn_Date': churn_date.date() if churn_date else None,
        'Tenure_Months': tenure, 'Monthly_Revenue': monthly_price, 'CLV': clv,
        'Support_Tickets': support_tickets, 'Login_Freq_Monthly': login_freq,
        'Status': status, 'Churn_Reason': churn_reason, 'Cohort': cohort,
    })

df = pd.DataFrame(rows)
df.to_csv('churn_data.csv', index=False)
print("✅ Dataset ready — 1,500 customers across 3 plans and 5 regions.\n")

# ── 2. DATA CLEANING ─────────────────────────────────────────────────────────
print("── Data Cleaning ──")
print(f"  Null values : {df[['CustomerID','Plan','Status','Tenure_Months']].isnull().sum().sum()}")
print(f"  Duplicates  : {df.duplicated().sum()}")
print(f"  Date range  : {df['Signup_Date'].min()} → {df['Signup_Date'].max()}\n")

# ── 3. KEY METRICS ───────────────────────────────────────────────────────────
churned = df[df['Status'] == 'Churned']
active  = df[df['Status'] == 'Active']

total_customers  = len(df)
churn_rate       = len(churned) / total_customers * 100
retention_rate   = 100 - churn_rate
avg_clv          = df['CLV'].mean()
avg_tenure_active= active['Tenure_Months'].mean()

print("── Key Metrics ──")
print(f"  Total Customers  : {total_customers:,}")
print(f"  Churn Rate       : {churn_rate:.1f}%")
print(f"  Retention Rate   : {retention_rate:.1f}%")
print(f"  Avg CLV          : ₹{avg_clv:.2f}")
print(f"  Avg Active Tenure: {avg_tenure_active:.1f} months\n")

# ── 4. CHURN BY PLAN ─────────────────────────────────────────────────────────
print("── Churn Rate by Plan ──")
plan_stats = df.groupby('Plan').agg(
    Total=('Status','count'),
    Churned=('Status', lambda x: (x=='Churned').sum())
).assign(ChurnRate=lambda x: (x['Churned']/x['Total']*100).round(1))
print(plan_stats.to_string(), "\n")

# ── 5. CHURN REASONS ─────────────────────────────────────────────────────────
print("── Top Churn Reasons ──")
print(churned['Churn_Reason'].value_counts().to_string(), "\n")

# ── 6. COHORT RETENTION ──────────────────────────────────────────────────────
print("── Monthly Cohort Retention Rate ──")
cohort_stats = df.groupby('Cohort').agg(
    Total=('Status','count'),
    Active=('Status', lambda x: (x=='Active').sum())
).assign(RetentionRate=lambda x: (x['Active']/x['Total']*100).round(1))
print(cohort_stats.sort_index().to_string(), "\n")

# ── 7. REGIONAL ANALYSIS ─────────────────────────────────────────────────────
print("── Churn & Engagement by Region ──")
reg_stats = df.groupby('Region').agg(
    ChurnRate=('Status', lambda x: (x=='Churned').mean()*100),
    AvgTickets=('Support_Tickets','mean'),
    AvgLogins=('Login_Freq_Monthly','mean')
).round(2)
print(reg_stats.sort_values('ChurnRate', ascending=False).to_string(), "\n")

# ── 8. DASHBOARD ─────────────────────────────────────────────────────────────
BG, CARD = '#0A0E1A', '#111827'
A1,A2,A3,A4,A5 = '#6366F1','#F59E0B','#10B981','#EF4444','#EC4899'
TEXT, SUB = '#F1F5F9', '#94A3B8'
PLAN_C = {'Basic': A4, 'Standard': A2, 'Premium': A3}

plt.rcParams.update({
    'figure.facecolor':BG,'axes.facecolor':CARD,'text.color':TEXT,
    'axes.labelcolor':TEXT,'xtick.color':SUB,'ytick.color':SUB,
    'axes.edgecolor':'#1E293B','grid.color':'#1E293B',
    'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,
})

fig = plt.figure(figsize=(20, 15), facecolor=BG)
gs  = gridspec.GridSpec(4, 4, figure=fig, hspace=0.58, wspace=0.38,
                         top=0.91, bottom=0.06, left=0.05, right=0.97)

# Title
tax = fig.add_axes([0, 0.93, 1, 0.07], facecolor='#0D1120')
tax.axis('off')
tax.text(0.5, 0.65, 'CUSTOMER RETENTION & CHURN ANALYSIS',
         ha='center', va='center', fontsize=20, fontweight='bold', color=TEXT, transform=tax.transAxes)
tax.text(0.5, 0.18, 'Subscription Business · 2023–2024  ·  Future Interns  ·  Data Science & Analytics — Shiv Kumar',
         ha='center', va='center', fontsize=9, color=SUB, transform=tax.transAxes)
tax.axhline(0, color=A1, linewidth=2, xmin=0.05, xmax=0.95)

# KPI Cards
kpis = [('Churn Rate', f'{churn_rate:.1f}%', A4),
        ('Retention Rate', f'{retention_rate:.1f}%', A3),
        ('Avg Customer CLV', f'₹{avg_clv:.0f}', A1),
        ('Avg Active Tenure', f'{avg_tenure_active:.1f} mo', A2)]
for i,(label,val,color) in enumerate(kpis):
    ax = fig.add_subplot(gs[0, i])
    ax.set_facecolor(CARD)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    rect = FancyBboxPatch((0.04,0.08),0.92,0.84,boxstyle='round,pad=0.02',
                          linewidth=2,edgecolor=color,facecolor='#161D30',
                          transform=ax.transAxes,clip_on=False)
    ax.add_patch(rect)
    ax.text(0.5,0.72,label,ha='center',va='center',fontsize=9,color=SUB,transform=ax.transAxes)
    ax.text(0.5,0.38,val,ha='center',va='center',fontsize=22,fontweight='bold',color=color,transform=ax.transAxes)
    ax.axhline(0.08,color=color,linewidth=3,xmin=0.1,xmax=0.9,alpha=0.4)

# Active vs Churned by Plan
ax1 = fig.add_subplot(gs[1, :2])
plan_order = ['Basic','Standard','Premium']
ps = plan_stats.loc[plan_order]
xi = np.arange(3); w = 0.3
ax1.bar(xi-w/2, [len(df[(df['Plan']==p)&(df['Status']=='Active')]) for p in plan_order],
        width=w, color=A3, label='Active', alpha=0.9)
ax1.bar(xi+w/2, ps['Churned'], width=w, color=A4, label='Churned', alpha=0.9)
ax1.set_xticks(xi); ax1.set_xticklabels(plan_order, fontsize=10)
ax1.set_title('Active vs Churned by Plan', color=TEXT, fontsize=11, pad=10, loc='left')
ax1.legend(facecolor=CARD, edgecolor='none', labelcolor=TEXT, fontsize=8)
ax1.grid(axis='y', alpha=0.3)
for idx,plan in enumerate(plan_order):
    cr = ps.loc[plan,'ChurnRate']
    ax1.text(idx+w/2, ps.loc[plan,'Churned']+5, f'{cr:.0f}% ch.', ha='center', color=A4, fontsize=7.5, fontweight='bold')

# Churn Reasons
ax2 = fig.add_subplot(gs[1, 2:])
reasons = churned['Churn_Reason'].value_counts().sort_values()
colors_r = [A4 if i==len(reasons)-1 else A4+'88' for i in range(len(reasons))]
bars = ax2.barh(reasons.index, reasons.values, color=colors_r, height=0.55)
ax2.set_title('Top Churn Reasons', color=TEXT, fontsize=11, pad=10, loc='left')
for bar,val in zip(bars, reasons.values):
    ax2.text(val+1, bar.get_y()+bar.get_height()/2,
             f'{val} ({val/len(churned)*100:.0f}%)', va='center', color=TEXT, fontsize=8)
ax2.grid(axis='x', alpha=0.3)

# Cohort Retention
ax3 = fig.add_subplot(gs[2, :2])
cs = cohort_stats.sort_index().reset_index().head(12)
x3 = range(len(cs))
ax3.fill_between(x3, cs['RetentionRate'], alpha=0.15, color=A3)
ax3.plot(x3, cs['RetentionRate'], color=A3, linewidth=2.5, marker='o',
         markersize=5, markerfacecolor=A2, markeredgecolor=A3)
ax3.set_xticks(x3); ax3.set_xticklabels([c[5:] for c in cs['Cohort']], fontsize=7.5, rotation=30)
ax3.set_title('Monthly Cohort Retention Rate (%)', color=TEXT, fontsize=11, pad=10, loc='left')
ax3.axhline(cs['RetentionRate'].mean(), color=A2, linestyle='--', linewidth=1.2,
            label=f"Avg {cs['RetentionRate'].mean():.1f}%")
ax3.legend(facecolor=CARD, edgecolor='none', labelcolor=TEXT, fontsize=8)
ax3.grid(axis='y', alpha=0.3)

# CLV Distribution
ax4 = fig.add_subplot(gs[2, 2:])
for plan in plan_order:
    ax4.hist(df[df['Plan']==plan]['CLV'], bins=20, alpha=0.6,
             label=plan, color=PLAN_C[plan], edgecolor='none')
ax4.set_title('Customer Lifetime Value Distribution by Plan', color=TEXT, fontsize=11, pad=10, loc='left')
ax4.set_xlabel('CLV (₹)', color=SUB, fontsize=8)
ax4.legend(facecolor=CARD, edgecolor='none', labelcolor=TEXT, fontsize=8)
ax4.grid(axis='y', alpha=0.3)

# Tenure Distribution
ax5 = fig.add_subplot(gs[3, :2])
ax5.hist(active['Tenure_Months'],  bins=15, alpha=0.7, color=A3, label='Active',  edgecolor='none')
ax5.hist(churned['Tenure_Months'], bins=15, alpha=0.7, color=A4, label='Churned', edgecolor='none')
ax5.axvline(active['Tenure_Months'].mean(),  color=A3, linestyle='--', linewidth=1.5)
ax5.axvline(churned['Tenure_Months'].mean(), color=A4, linestyle='--', linewidth=1.5)
ax5.set_title('Tenure Distribution: Active vs Churned', color=TEXT, fontsize=11, pad=10, loc='left')
ax5.set_xlabel('Tenure (Months)', color=SUB, fontsize=8)
ax5.legend(facecolor=CARD, edgecolor='none', labelcolor=TEXT, fontsize=8)
ax5.grid(axis='y', alpha=0.3)

# Regional Churn & Engagement
ax6 = fig.add_subplot(gs[3, 2:])
rs = df.groupby('Region').agg(
    ChurnRate=('Status', lambda x: (x=='Churned').mean()*100),
    AvgTickets=('Support_Tickets','mean'),
    AvgLoginFreq=('Login_Freq_Monthly','mean')
).reset_index().sort_values('ChurnRate', ascending=False)
xi6 = np.arange(len(rs)); w6 = 0.28
ax6.bar(xi6-w6, rs['ChurnRate'],    width=w6, color=A4, label='Churn Rate %',   alpha=0.9)
ax6.bar(xi6,    rs['AvgTickets']*5, width=w6, color=A2, label='Avg Tickets ×5', alpha=0.9)
ax6.bar(xi6+w6, rs['AvgLoginFreq'], width=w6, color=A1, label='Avg Logins/mo',  alpha=0.9)
ax6.set_xticks(xi6); ax6.set_xticklabels(rs['Region'], fontsize=9)
ax6.set_title('Churn, Support & Engagement by Region', color=TEXT, fontsize=11, pad=10, loc='left')
ax6.legend(facecolor=CARD, edgecolor='none', labelcolor=TEXT, fontsize=7.5)
ax6.grid(axis='y', alpha=0.3)

plt.savefig('churn_dashboard.png', dpi=160, bbox_inches='tight', facecolor=BG)
print("✅ Dashboard saved as churn_dashboard.png")
