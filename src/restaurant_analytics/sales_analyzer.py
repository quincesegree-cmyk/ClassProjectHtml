import pandas as pd
import numpy as np

class SalesAnalyzer:
    """Analyze restaurant sales data."""

    def __init__(self, sales_df, menu_df, customer_df):
        self.sales_df = sales_df
        self.menu_df = menu_df
        self.customer_df = customer_df

    def get_revenue_summary(self):
        """Calculate total revenue metrics."""
        total_revenue = self.sales_df['total_amount'].sum()
        total_orders = len(self.sales_df)
        avg_order_value = self.sales_df['total_amount'].mean()

        return {
            'total_revenue': total_revenue,
            'total_orders': total_orders,
            'avg_order_value': avg_order_value,
            'revenue_by_payment': self.sales_df.groupby('payment_method')['total_amount'].sum(),
            'daily_revenue': self.sales_df.groupby(self.sales_df['date'].dt.date)['total_amount'].sum()
        }

    def get_popular_items(self, top_n=5):
        """Find most popular menu items."""
        item_sales = self.sales_df.groupby('item_name').agg({
            'quantity': 'sum',
            'total_amount': 'sum'
        }).sort_values('total_amount', ascending=False)
        return item_sales.head(top_n)

    def get_category_performance(self):
        """Analyze performance by category."""
        return self.sales_df.groupby('category').agg({
            'quantity': 'sum',
            'total_amount': ['sum', 'mean'],
            'order_id': 'count'
        }).round(2)

    def calculate_profit_margins(self):
        """Calculate profit margins by merging sales with menu costs."""
        merged = self.sales_df.merge(self.menu_df[['item_name', 'cost', 'price']], on='item_name', how='left')
        merged['profit'] = merged['total_amount'] - (merged['quantity'] * merged['cost'])
        merged['margin_percent'] = (merged['profit'] / merged['total_amount'] * 100).round(2)

        return merged.groupby('item_name').agg({
            'profit': 'sum',
            'margin_percent': 'mean',
            'total_amount': 'sum'
        }).sort_values('profit', ascending=False)