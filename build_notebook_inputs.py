from pathlib import Path
import argparse
import pandas as pd
import numpy as np

src = Path("CSV files").resolve()
parser=argparse.ArgumentParser(description='Build CSV inputs for the Olist analysis notebook.')
parser.add_argument('--output-dir', type=Path, default=src, help='Directory to write derived CSVs (defaults to the project folder).')
out=parser.parse_args().output_dir.resolve()
out.mkdir(parents=True, exist_ok=True)
read=lambda name, **kw: pd.read_csv(src/name, **kw)
customers=read('olist_customers_dataset.csv', dtype={'customer_zip_code_prefix':'string'})
orders=read('olist_orders_dataset.csv')
items=read('olist_order_items_dataset.csv')
payments=read('olist_order_payments_dataset.csv')
reviews=read('olist_order_reviews_dataset.csv')
products=read('olist_products_dataset.csv')
translations=read('product_category_name_translation.csv')
orders['order_purchase_timestamp']=pd.to_datetime(orders.order_purchase_timestamp,errors='coerce')
for col in ['order_delivered_customer_date','order_estimated_delivery_date']:
    orders[col]=pd.to_datetime(orders[col],errors='coerce')
orders['eligible']=~orders.order_status.isin(['canceled','unavailable'])
elig=orders[orders.eligible].copy()

# Customer counts by state, with both aliases used by existing notebook cells.
state=(customers.groupby('customer_state').customer_unique_id.nunique().rename('total_customers').reset_index())
state['total_customer']=state.total_customers
state.to_csv(out/'customer_by_state.csv',index=False)

# RFM segment counts using the thresholds and segment mapping in advance_matrix.sql.
cm=customers[['customer_id','customer_unique_id']].drop_duplicates().merge(elig[['order_id','customer_id','order_purchase_timestamp']],on='customer_id',how='inner')
max_date=orders.order_purchase_timestamp.max()
recency=(max_date.normalize()-cm.groupby('customer_unique_id').order_purchase_timestamp.max().dt.normalize()).dt.days
freq=cm.groupby('customer_unique_id').order_id.nunique()
ci=items.merge(cm[['customer_unique_id','order_id']],on='order_id',how='inner')
ci['spent']=ci.price.fillna(0)+ci.freight_value.fillna(0)
mon=ci.groupby('customer_unique_id').spent.sum()
rfm=pd.concat([recency.rename('raw_recency'),freq.rename('raw_frequency'),mon.rename('raw_monetary')],axis=1).fillna(0)
r=np.select([rfm.raw_recency<=30,rfm.raw_recency<=90,rfm.raw_recency<=180,rfm.raw_recency<=360],[5,4,3,2],default=1)
f=np.select([rfm.raw_frequency>=5,rfm.raw_frequency>=3,rfm.raw_frequency==2,(rfm.raw_frequency==1)&(rfm.raw_monetary>1500)],[5,4,3,2],default=1)
m=np.select([rfm.raw_monetary>=7500,rfm.raw_monetary>=5000,rfm.raw_monetary>=3000,rfm.raw_monetary>=1000],[5,4,3,2],default=1)
rfm['R_score']=r; rfm['F_score']=f; rfm['M_score']=m; rfm['rfm_code']=[f'{a}{b}{c}' for a,b,c in zip(r,f,m)]
conds=[rfm.rfm_code.isin(['555','554','545','455','454','544']), rfm.rfm_code.str.startswith('5') | (rfm.rfm_code.str.startswith('4') & ((rfm.F_score>=3)|(rfm.M_score>=3))), (rfm.R_score==1)&(rfm.F_score>=4)&(rfm.M_score>=4),rfm.rfm_code.isin(['311','322','312','321']),rfm.rfm_code.isin(['111','112','121','122','211'])]
rfm['customer_segment']=np.select(conds,['Champions','Loyal Customers','Cant Lose Them','About to Sleep','Lost / Hibernating'],default='Regular Customers')
rfm.groupby('customer_segment').size().rename('total_customers').reset_index().to_csv(out/'rfm_segments.csv',index=False)

# Cohort retention by first eligible purchase month; first five activity months.
co=cm[['customer_unique_id','order_id','order_purchase_timestamp']].copy()
co['activity_month']=co.order_purchase_timestamp.dt.to_period('M')
co['cohort_period']=co.groupby('customer_unique_id').activity_month.transform('min')
co['month_num']=(co.activity_month.dt.year-co.cohort_period.dt.year)*12+(co.activity_month.dt.month-co.cohort_period.dt.month)
co=co[co.month_num.between(0,4)]
cohort_sizes=co.loc[co.month_num.eq(0)].groupby('cohort_period').customer_unique_id.nunique()
ret=co.groupby(['cohort_period','month_num']).customer_unique_id.nunique().unstack(fill_value=0)
ret=ret.div(cohort_sizes,axis=0).mul(100)
ret.columns=[f'Month {int(c)}' for c in ret.columns]
for c in [f'Month {i}' for i in range(5)]:
    if c not in ret: ret[c]=np.nan
ret=ret[[f'Month {i}' for i in range(5)]]
ret.insert(0,'Cohort Month',[p.strftime('%b %Y') for p in ret.index])
ret.to_csv(out/'cohort_retention.csv',index=False)

# Monthly product revenue and order count for eligible orders.
monthly=elig.dropna(subset=['order_purchase_timestamp']).copy()
monthly['period']=monthly.order_purchase_timestamp.dt.to_period('M')
rev=items.merge(monthly[['order_id','period']],on='order_id',how='inner').groupby('period').price.sum()
ord=monthly.groupby('period').order_id.nunique()
mt=pd.concat([ord.rename('total_orders'),rev.rename('total_revenue')],axis=1).fillna(0).reset_index()
mt['yr']=mt.period.dt.year; mt['mo']=mt.period.dt.month; mt['month_year']=mt.period.dt.strftime('%b %Y')
mt[['yr','mo','month_year','total_orders','total_revenue']].to_csv(out/'monthly_trend.csv',index=False)

# Category-level item count, product revenue, and mean unit price.
cat=items.merge(elig[['order_id']],on='order_id',how='inner').merge(products[['product_id','product_category_name']],on='product_id',how='left').merge(translations,on='product_category_name',how='left')
cat['category']=cat.product_category_name_english.fillna(cat.product_category_name).fillna('Unknown')
cat=(cat.groupby('category').agg(units_sold=('order_item_id','count'),total_revenue=('price','sum'),avg_price=('price','mean')).reset_index().sort_values('total_revenue',ascending=False))
cat.to_csv(out/'category_bubble.csv',index=False)

# Delivered orders grouped by delay from estimated delivery, joined to reviews.
deliv=orders[(orders.order_status=='delivered') & orders.order_delivered_customer_date.notna() & orders.order_estimated_delivery_date.notna()].copy()
deliv['days_late']=(deliv.order_delivered_customer_date.dt.normalize()-deliv.order_estimated_delivery_date.dt.normalize()).dt.days
labels=np.select([deliv.days_late<=0,deliv.days_late<=3,deliv.days_late<=7],['On Time / Early','Slightly Late (1-3 days)','Late (4-7 days)'],default='Very Late (7+ days)')
deliv['delivery_status']=labels
revw=reviews[['order_id','review_score']].dropna().drop_duplicates()
dr=deliv[['order_id','delivery_status']].merge(revw,on='order_id',how='inner')
dr['positive']=(dr.review_score>=4).astype(int)
dsum=dr.groupby('delivery_status').agg(total_orders=('order_id','nunique'),avg_review_score=('review_score','mean'),positive_pct=('positive','mean')).reset_index()
dsum['avg_review_score']=dsum.avg_review_score.round(2); dsum['positive_pct']=(dsum.positive_pct*100).round(2)
dsum.to_csv(out/'delivery_reviews.csv',index=False)

# Payment type and installment distribution by order.
pay=payments.merge(elig[['order_id']],on='order_id',how='inner')
pay=(pay.groupby(['payment_type','payment_installments']).order_id.nunique().rename('total_orders').reset_index())
pay.to_csv(out/'payment_installments.csv',index=False)

print('Derived notebook inputs:')
for f in ['customer_by_state.csv','rfm_segments.csv','cohort_retention.csv','monthly_trend.csv','category_bubble.csv','delivery_reviews.csv','payment_installments.csv']:
    d=pd.read_csv(out/f)
    print(f, len(d), list(d.columns))

